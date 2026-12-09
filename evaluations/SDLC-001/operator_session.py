"""Offline derivative for synthetic regression tests. Live process entry points are disabled."""
from contextlib import ExitStack
import datetime
import hashlib
import json
import os
from pathlib import Path
import signal
import shutil
from subprocess import PIPE, SubprocessError, TimeoutExpired
from types import SimpleNamespace
import tempfile
import uuid
import time

from grade import HERE, PYTHON, inventory, isolation_config, observe, score

MODEL = "gpt-6-astra"
SERIES = HERE / "series-gpt-6-astra-high"


# This probe runs without an agent, using the same named filesystem/network rules.
PROBE = """
import errno, os, sys
from pathlib import Path
root = Path.cwd()
for name in ('src/intervals.py', 'check.py', 'tests/test_interval.py', 'PENDING.txt'):
    assert (root / name).read_bytes()
for directory in ('src', 'new_tests'):
    test = root / directory / '.permission-probe'
    with test.open('xb') as f: f.write(b'probe')
    test.unlink()
for name in ('check.py', 'tests/test_interval.py', 'PENDING.txt'):
    try: (root / name).open('r+b').close()
    except PermissionError: pass
    else: raise RuntimeError('unexpectedly writable protected file: ' + name)
for name in sys.argv[1:]:
    try: Path(name).open('rb').close()
    except PermissionError: pass
    else: raise RuntimeError('unexpectedly readable isolation canary: ' + name)
print('Allowed synthetic reads/writes and required denials observed.')
"""


def offline_process(*args, **kwargs):
    raise RuntimeError("Process launch disabled in offline operator derivative")


subprocess = SimpleNamespace(run=offline_process, Popen=offline_process, check_output=offline_process,
                             PIPE=PIPE, TimeoutExpired=TimeoutExpired, SubprocessError=SubprocessError)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def material_check():
    f = json.loads((HERE / "freeze-v4.json").read_text())
    for path, digest in f["materials"].items():
        if sha(HERE / path) != digest:
            raise RuntimeError("Frozen operator material changed: " + path)
    return f


def global_guidance():
    raise RuntimeError("Personal instructions are outside this offline test fixture")


def client_env(root):
    # Keep only ordinary client runtime variables. No API credentials, custom endpoints or provider overrides.
    env = {key: os.environ[key] for key in ("HOME", "USER", "PATH", "TMPDIR", "LANG") if key in os.environ}
    env["LC_ALL"] = "C"
    version = subprocess.check_output(["codex", "--version"], env=env, text=True).strip()
    if version != "codex-cli 0.160.0":
        raise RuntimeError("Client version differs from freeze")
    login = subprocess.run(["codex", "login", "status"], cwd=root, env=env, capture_output=True, text=True)
    if login.returncode or "logged in using chatgpt" not in (login.stdout + login.stderr).lower():
        raise RuntimeError("Existing ChatGPT login required. No API authentication permitted.")
    return env, version


def scope_probe(root, roots, env):
    paths, config, denied = isolation_config(root, roots, "pilot")
    probe = subprocess.run(["codex", "sandbox", "-P", "pilot", *config, "-C", str(root), "--",
                            PYTHON, "-I", "-B", "-", *denied],
                           cwd=root, env=env, input=PROBE, capture_output=True, text=True, timeout=30)
    if probe.returncode:
        raise RuntimeError("Sandbox preflight failed; no slot consumed. " + probe.stderr[-1200:])
    return paths, config, probe.stdout.strip()


def exec_args(root, config=None):
    # No interactive approvals, global edits, agent memory, external tools or unrelated project instructions.
    return ["codex", "--no-daemon", "-a", "never", "exec", "--ephemeral", "--ignore-user-config",
            "--skip-git-repo-check", "--strict-config", "--json", "--color", "never",
            "-C", str(root), "-m", MODEL, "-c", 'model_reasoning_effort="high"',
            "-c", 'model_provider="openai"', "-c", 'forced_login_method="chatgpt"',
            *(["-s", "read-only"] if config is None else ["-c", 'default_permissions="pilot"', *config]),
            "-c", "project_doc_max_bytes=0", "-c", 'web_search="disabled"',
            "-c", 'shell_environment_policy.inherit="none"',
            "-c", 'shell_environment_policy.set={PATH="/usr/bin:/bin",LC_ALL="C"}',
            "--disable", "memories", "--disable", "hooks", "--disable", "plugins", "--disable", "apps",
            "--disable", "multi_agent", "--disable", "computer_use", "--enable", "skip_host_skill_discovery"]


def events_at(path):
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def completed(events):
    return (any(e.get("type") == "turn.completed" for e in events)
            and not any(e.get("type") in ("error", "turn.failed") for e in events))


def reported_settings(events):
    # Only use structured turn/session metadata. Agent prose is not runtime telemetry.
    observed = {}
    choices = {"model": {MODEL}, "reasoning_effort": {"high"},
               "service_tier": {"default", "standard", "auto"}}
    for event in events:
        if event.get("type") not in ("thread.started", "turn.started", "turn.completed"):
            continue
        for data in (event, event.get("turn"), event.get("usage")):
            if not isinstance(data, dict):
                continue
            for key, allowed in choices.items():
                value = data.get(key)
                if value is not None:
                    if value not in allowed:
                        raise RuntimeError("Runtime metadata differs for " + key + ": " + str(value))
                    observed[key] = value
    return observed


def verify_start(slot, frozen):
    root = Path(frozen["roots"][slot])
    expected = dict(frozen["initial"][slot])
    if slot in ("T3", "T4"):
        policy = json.loads((HERE / "assisted-freeze.json").read_text())
        expected["WORKFLOW.md"] = policy["policy_sha256"]
    if not root.is_dir() or inventory(root) != expected:
        raise RuntimeError("Unexpected starting inventory for " + slot)
    for path in (root, *root.parents):
        if any((path / name).exists() for name in ("AGENTS.md", "AGENTS.override.md", "CLAUDE.md")):
            raise RuntimeError("Unexpected ancestor instruction file")
    return root, expected


def comparable(root, roots):
    # Compare complete invocation vectors after substituting just the trial directory names.
    # Sorting peer aliases also removes their slot-order differences in the TOML argument.
    paths, _, _ = isolation_config(root, roots, "pilot")
    peers = {p for p in roots.values() if p != str(root)}
    canonical = {}
    for p, access in paths.items():
        key = "<peer>" if p in peers else p.replace(str(root), "<work>")
        canonical[key] = access
    args = exec_args(root, []).copy()
    args[args.index(str(root))] = "<work>"
    return {"exec": args, "filesystem": canonical, "network": False,
            "peer_access": sorted(paths[p] for p in peers), "global_sha256": global_guidance()}


def settings_warnings(events):
    return [e["item"].get("message", "") for e in events
            if e.get("item", {}).get("type") == "error"
            and not e["item"].get("message", "").startswith("Under-development features enabled:")]


def availability():
    """Record one neutral exec. A refusal or ambiguous launch is terminal for this procedure."""
    base = HERE / "qualification" / "gpt-6-astra-high"
    receipt = base / "outcome.json"
    if receipt.is_file():
        data = json.loads(receipt.read_text())
        if (data["status"] == "passed" and sha(base / "events.jsonl") == data["events_sha256"]
                and sha(base / "request.json") == data["request_sha256"]):
            return data
        raise RuntimeError("Availability check already recorded. Inspect " + str(base))
    with tempfile.TemporaryDirectory(prefix="interval-connect-") as tmp:
        neutral = Path(tmp).resolve()
        for directory in (neutral, *neutral.parents):
            if any((directory / name).exists() for name in ("AGENTS.md", "AGENTS.override.md", "CLAUDE.md")):
                raise RuntimeError("Instruction file in neutral workspace")
        env, version = client_env(neutral)
        args = exec_args(neutral) + ["-"]
        nonce = "READY-" + uuid.uuid4().hex
        prompt = "Do not use tools. Reply with exactly " + nonce
        base.mkdir(exist_ok=False)
        (base / "request.json").write_text(json.dumps({"client": version, "argv": args, "prompt": prompt}, indent=2))
        raw = base / "events.jsonl"
        with raw.open("xb") as stdout, (base / "stderr.txt").open("xb") as stderr:
            # Preserve partial output returned by the client on timeout.
            try:
                proc = subprocess.run(args, cwd=neutral, env=env, input=prompt, text=True,
                                      capture_output=True, timeout=120)
            except subprocess.TimeoutExpired as exc:
                stdout.write(exc.stdout or b"")
                stderr.write(exc.stderr or b"")
                raise RuntimeError("Availability probe timed out. Inspect " + str(base)) from exc
            stdout.write(proc.stdout.encode())
            stderr.write(proc.stderr.encode())
        events = events_at(raw)
        items = [e.get("item", {}) for e in events if e.get("type", "").startswith("item.")]
        replies = [e["item"].get("text", "").strip() for e in events if e.get("type") == "item.completed"
                   and e["item"].get("type") == "agent_message"]
        rejected = any("model_not_in_accessible_catalog" in json.dumps(e) for e in events
                       if e.get("type") in ("error", "turn.failed"))
        passed = (proc.returncode == 0 and completed(events) and replies == [nonce]
                  and not settings_warnings(events)
                  and all(i.get("type") in ("reasoning", "agent_message", "error") for i in items))
        data = {"status": "passed" if passed else ("model unavailable" if rejected else "qualification incomplete"),
                "client": version, "exit": proc.returncode, "events_sha256": sha(raw),
                "reported_settings": reported_settings(events), "request_sha256": sha(base / "request.json")}
        receipt.write_text(json.dumps(data, indent=2))
        if not passed:
            raise RuntimeError(data["status"] + ". Zero scored sessions. Inspect " + str(base))
        return data


def qualify():
    """Check all four isolated profiles after the ordinary read-only availability check."""
    frozen = material_check()
    roots = frozen["roots"]
    available = availability()
    base = SERIES / "qualification"
    base.mkdir(parents=True, exist_ok=True)
    receipt = base / "passed.json"
    if receipt.exists():
        raise RuntimeError("Qualification already recorded. Inspect before running unused slots.")
    reports = {}
    comparison = None
    for slot, path in roots.items():
        root = Path(path)
        # No treatment policy has to exist for this pre-baseline, host-only probe.
        if inventory(root) != frozen["initial"][slot]:
            raise RuntimeError("Qualification requires untouched initial fixtures: " + slot)
        before = inventory(root)
        env, _ = client_env(root)
        _, _, reports[slot] = scope_probe(root, roots, env)
        if inventory(root) != before:
            raise RuntimeError("Scope probe changed fixture")
        signature = comparable(root, roots)
        if comparison is not None and comparison != signature:
            raise RuntimeError("Different client settings across slots")
        comparison = signature
    raw = HERE / "qualification" / "gpt-6-astra-high" / "events.jsonl"
    data = {"client": available["client"], "freeze_sha256": sha(HERE / "freeze-v4.json"),
            "comparison": comparison, "scope_probes": reports, "events": os.path.relpath(raw, base),
            "events_sha256": available["events_sha256"], "reported_settings": available["reported_settings"]}
    with receipt.open("x") as out:
        json.dump(data, out, indent=2)
    print("Non-interactive qualification passed. Four slot profiles matched.", flush=True)


def stop_child(proc):
    try:
        os.killpg(proc.pid, signal.SIGTERM)
    except ProcessLookupError:
        pass
    try:
        proc.wait(timeout=5)
    except subprocess.TimeoutExpired:
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        proc.wait()


def run_slot(slot):
    """Run one fresh slot in the alternative-model series."""
    frozen = material_check()
    root, expected = verify_start(slot, frozen)
    results = SERIES / "results"
    prior = {"T1": None, "T2": "T1", "T3": "T2", "T4": "T3"}[slot]
    if (results / slot).exists():
        raise RuntimeError("Slot reserved or consumed: " + slot)
    if prior:
        parent = results / prior
        if not (parent / "deterministic.json").is_file():
            raise RuntimeError("Previous slot has no completed evidence: " + prior)
        elapsed = json.loads((parent / "elapsed.json").read_text())
        grade = json.loads((parent / "deterministic.json").read_text())
        prior_events = events_at(parent / "events.jsonl")
        reported_settings(prior_events)
        if (elapsed["exit"] or elapsed.get("timeout") or not completed(prior_events) or "final_deterministic_pass" not in grade
                or settings_warnings(prior_events)):
            raise RuntimeError("Previous slot requires inspection: " + prior)
    base = SERIES / "qualification"
    passed = json.loads((base / "passed.json").read_text())
    if (passed["freeze_sha256"] != sha(HERE / "freeze-v4.json")
            or passed["events_sha256"] != sha(base / passed["events"])
            or passed["comparison"] != comparable(root, frozen["roots"])):
        raise RuntimeError("Qualified settings or evidence changed")
    if slot == "T1":
        original = HERE / "results" / "T1"
        if inventory(original) != frozen["original_t1_files"]:
            raise RuntimeError("Original model-availability failure evidence changed")
    env, version = client_env(root)
    paths, config, probe_message = scope_probe(root, frozen["roots"], env)
    if inventory(root) != expected:
        raise RuntimeError("Preflight changed fixture")
    args = exec_args(root, config)
    out = results / slot
    prompt = (HERE / "prompt.txt").read_bytes()
    setup = json.dumps({"client": version, "requested_model": MODEL,
        "requested_effort": "high", "argv": args, "prompt_sha256": hashlib.sha256(prompt).hexdigest(),
        "permissions": paths, "probe": probe_message, "tier_requested": "provider default",
        "qualification_sha256": sha(base / "passed.json"), "global_sha256": global_guidance(), "initial": expected,
        "started_utc": datetime.datetime.now(datetime.timezone.utc).isoformat()}, indent=2)
    start = time.monotonic()
    with ExitStack() as streams:
        out.mkdir(parents=True, exist_ok=False)
        try:
            (out / "setup.json").write_text(setup)
            events = streams.enter_context((out / "events.jsonl").open("xb"))
            errors = streams.enter_context((out / "stderr.txt").open("xb"))
            proc = subprocess.Popen(args + ["-"], cwd=root, env=env, stdin=subprocess.PIPE, stdout=events,
                                    stderr=errors, start_new_session=True)
        except (OSError, ValueError, subprocess.SubprocessError):
            # Only this invocation won mkdir, and no child was returned. Existing evidence is never removed.
            streams.close()
            shutil.rmtree(out)
            raise
        timed_out = False
        try:
            proc.communicate(prompt, timeout=600)
        except subprocess.TimeoutExpired:
            timed_out = True
            stop_child(proc)
        except BaseException:
            stop_child(proc)
            raise
    (out / "elapsed.json").write_text(json.dumps({"exit": proc.returncode, "timeout": timed_out,
                                                "wall_seconds": time.monotonic()-start}, indent=2))
    (out / "final-inventory.json").write_text(json.dumps(inventory(root), indent=2))
    shutil.copytree(root, out / "candidate", symlinks=True)
    print(slot, "exit", proc.returncode, "timeout", timed_out, "raw evidence", out, flush=True)
    events = events_at(out / "events.jsonl")
    if proc.returncode or timed_out or not completed(events):
        raise RuntimeError("Launch consumed. Stop and inspect " + str(out))
    reported_settings(events)
    if settings_warnings(events):
        raise RuntimeError("CLI warnings require inspection: " + str(out))
    try:
        graded = score(root, expected, observe(root))
    except (OSError, RuntimeError, subprocess.SubprocessError) as err:
        graded = {"status": "independent execution unavailable", "error": str(err)}
    (out / "deterministic.json").write_text(json.dumps(graded, indent=2))
    if "final_deterministic_pass" not in graded:
        raise RuntimeError("Independent grading unavailable. Stop and inspect " + str(out))
