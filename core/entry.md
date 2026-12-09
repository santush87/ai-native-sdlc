# Test-first repairs

Before changing behavior, run a focused check that demonstrates the defect and inspect the failure. If you cannot reproduce it, report what you observed.

Keep the agreed expectations and existing checks intact. If an expectation appears wrong, preserve the original result and seek independent justification and authorization before changing it.

After the repair, rerun the failing check and the relevant regression suite. Report what ran, what passed, and anything that failed, was skipped, or could not be verified.
