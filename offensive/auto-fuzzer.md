[Portfolio](../README.md) / [Test results](../docs/RESULTS.md)

# Auto-Fuzzer

I checked two different questions. Did the JSON report preserve the HTTP result? Did the response flag agree with a human-readable review label?

![Recorded flags and confusion counts](../docs/demos/auto.svg)

```mermaid
flowchart TD
  A[Fixed synthetic responses] --> B[Collect status and review flag]
  B --> C[JSON summary without response text]
  C --> D[Compare with fixed labels]
  D --> E[Count missed cases and false alarms]
```

## Read the results locally

After [setup](../tests/README.md), run `python -m tests.measure` from the repository root. The last section scores [recorded flags](../tests/response_flags.json) against the [labelled examples](../tests/response_labels.json). It reads the saved observations offline.

In the transport check I saw the expected 200 and 503 for both GET and POST. For the classification check I used one local health route and the same harmless input throughout. Only the fixture response changed. Each response returned HTTP 200.

The rule flagged 6 of 10 responses marked for review and 3 of 10 ordinary responses. A routine password reset notice triggered a warning. The flag missed a synthetic contact detail. I would read the original lab context before drawing conclusions from a warning.

These checks cover response handling. They do not validate automatic route discovery, external systems or real-world vulnerability detection. Empty output can also mean no responses were recorded.

[Source](auto_fuzzer.py) · [Scoring code](../tests/measure.py)
