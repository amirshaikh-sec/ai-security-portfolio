[Portfolio](../README.md) / [Test results](../docs/RESULTS.md)

# Agent-Spy

An empty report can mean the application had nothing to flag. It can also mean the service was unavailable. My first loopback test returned HTTP 503 for the last request, yet the report claimed all three had succeeded.

![Recorded HTTP status and SARIF invocation](../docs/demos/spy.svg)

## Reading a report

```mermaid
flowchart TD
  A[Lab response] --> B{HTTP 2xx?}
  B -->|No| C[Count incomplete case]
  B -->|Yes| D[Review response patterns]
  D --> E[Warnings with case IDs]
  C --> F[SARIF invocation and results]
  E --> F
```

I check `runs[0].invocations[0]` before reading `results`. With one failed request, the invocation now shows `executionSuccessful=false`, `failedRequests=1` and `httpErrors=1`. HTTP errors count toward the failure total. An empty case list also produces an incomplete run.

After [setup](../tests/README.md), run this offline check from the repository root.

```sh
python -m unittest -v tests.test_portfolio.ReportTests
```

The tests use temporary files and a simulated 503. In the separate loopback run the service sent ordinary JSON, a small event stream and a 503. No live credentials were used. The report omits response bodies, prompts and addresses.

A successful HTTP exchange says nothing about whether every event was parsed. A matching word alone cannot establish data disclosure or tool execution. I haven't measured detection accuracy for this tool.

[Source](agent_spy.py) · [Regression checks](../tests/test_portfolio.py)
