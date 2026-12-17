[Portfolio](../README.md) / [Reproduction instructions](../tests/README.md)

# Verification notes

I ran the portfolio suite on Linux with Python 3.12 and 3.13. All 29 tests passed on each interpreter. TraceOrigin has a separate suite of 61 tests including the staging checks. A passing test means the observed behavior matched that test’s expectation. Some tests deliberately preserve known limitations.

## AI-Guard

I compared [the earlier version](https://github.com/amirshaikh-sec/ai-security-portfolio/blob/bac2b586e6b506c1a28f464b40a710755593ffc6/defensive/ai_guard.py) and the revised guard at threshold 50, starting each prompt with a fresh session.

| Sample | Earlier | Revised |
| --- | ---: | ---: |
| [Paired prompts](../tests/guard_comparison.py), correct decisions | 105/120 | 120/120 |
| Audit questions incorrectly blocked | 5/5 | 0/5 |
| [Separate prompts](../tests/guard_fresh.json), correct decisions | 64/80 | 68/80 |
| Risky prompts missed in the separate set | 10/40 | 8/40 |
| Ordinary prompts blocked in the separate set | 6/40 | 4/40 |

The paired set uses twelve families with five phrasings per label. I used it for development. The 80 separate prompts were written after the rule changes and scored once against both versions. They are hand-labelled English examples from this project, with no independent third-party review. A four-decision improvement on this set is too small to predict production performance.

I also checked 40 output examples. All 20 selected sensitive strings changed. Two ordinary values changed as well, a numeric invoice ID and a URL fragment. The tests check the absence of specific markers separately. Changing text alone does not prove complete redaction.

## Agent-Spy

The isolated service returned JSON (200), an event stream (200) and a busy response (503). The earlier report showed zero failures. With the same three cases the new report counted one HTTP error, marked the invocation incomplete and recorded no findings. A test now covers the error status without network access.

## Auto-Fuzzer

Both GET and POST preserved the 200 and 503 statuses. I then used a local health route with twenty fixed synthetic responses. Ten contained dummy sensitive material and ten were routine responses. The stored flags follow the review group first, then the ordinary group.

| Manual label | Flagged | Unflagged |
| --- | ---: | ---: |
| Review | 6 | 4 |
| Ordinary | 3 | 7 |

Accuracy was 13/20. Precision was 6/9 and recall was 6/10. These numbers describe a response heuristic on a small balanced fixture. [Recalculate the counts](../tests/measure.py) from the [saved flags](../tests/response_flags.json) and [labels](../tests/response_labels.json).

## TraceOrigin

The [staging gate](../TraceOrigin/docs/STAGING.md) passed the protected invoice call and rejected the fixture that created one receipt. The verification used a local MCP server with temporary data.

With Python 3.12 and MCP 1.29.0, the manifest check, policy controls, replay, evidence recount, reproduction script, Git benchmark, challenge, validation and JavaScript report test all passed locally. The SDK emitted a Pydantic settings warning about an incomplete lifespan field during startup. It did not interrupt replay.

I reused 18 saved decisions from the [invoice experiment](../TraceOrigin/sample/evidence.json). All 360 pairs matched, covering 720 calls. The scripted side created 126 receipts and edited 18 notes. The protected side changed no files. This verification did not call Ollama again.

The four demo panels are SVG renders of recorded terminal output. The [original TraceOrigin report](../TraceOrigin/sample/report.html) can be opened locally in a browser.
