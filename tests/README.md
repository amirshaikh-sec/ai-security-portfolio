[Portfolio](../README.md) / [Results](../docs/RESULTS.md)

# Run the portfolio checks

Use Python 3.12 or 3.13. From the repository root, create a virtual environment with `python -m venv .venv`. Activate it with `.venv\Scripts\Activate.ps1` in PowerShell or `source .venv/bin/activate` in Bash.

```sh
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m tests.measure
python -m tests.guard_review
```

The tests run offline after installation. They use synthetic data and temporary reports. [TraceOrigin](../TraceOrigin/README.md#reproduce-without-a-model) has a separate environment and workflow.

## What the commands check

- [AI-Guard](../defensive/README.md) runs the [development cases](guard_samples.json), [paired comparisons](guard_comparison.py) and [separate review](guard_fresh.json). The older 20-prompt review became a regression set after the policy was revised.
- [Agent-Spy](../offensive/agent-spy.md) has checks for report privacy, empty input, a stale report and an HTTP 503. The tests mock the transport.
- [Auto-Fuzzer](../offensive/auto-fuzzer.md) has export privacy checks. The measurement command rescores saved flags without calling a service.

[Raw counts](results.json) are checked against the current guard and saved response flags. If a change alters a count, inspect the individual decisions before updating the expected file. The fixed fixtures are public and should be treated as regression data in future revisions.

## Output privacy

Local report files may contain information from previous versions. Ignore rules apply only to untracked files. Use synthetic data. This suite does not inspect shell history, validate every SARIF schema constraint or establish detection accuracy on third-party systems.
