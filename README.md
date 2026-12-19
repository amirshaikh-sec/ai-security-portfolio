# AI security portfolio

I study what happens between an AI assistant's reply and the action a system actually takes. My projects use small, repeatable experiments so you can inspect the evidence and run the checks yourself.

## Projects

| Project | Question | Start here |
| --- | --- | --- |
| [SCOPELOCK](https://github.com/amirshaikh-sec/scopelock) | What if the bank account behind a vendor ID changes after approval? | [Payment walkthrough](https://github.com/amirshaikh-sec/scopelock#try-the-payment-example) · [Study](https://github.com/amirshaikh-sec/scopelock/blob/main/docs/ScopeLock-Study.pdf) |
| [TraceOrigin](https://github.com/amirshaikh-sec/traceorigin) | Can a tool return the correct answer while changing files it should only read? | [Staging check](https://github.com/amirshaikh-sec/traceorigin/blob/main/docs/STAGING.md) · [Study](https://github.com/amirshaikh-sec/traceorigin/blob/main/docs/STUDY.md) |
| [RecallGuard](https://github.com/amirshaikh-sec/recallguard) | Can a migration copy every permission and still expose a restricted summary? | [Demo](https://github.com/amirshaikh-sec/recallguard#run-the-local-example) · [Database adapters](https://github.com/amirshaikh-sec/recallguard/blob/main/DATABASES.md) |

[Research index](security-research/) · [Prompt injection case studies](prompt-injection/) · [Tool evaluations](#tools-and-test-results)

## TraceOrigin field notes

[Standalone project](https://github.com/amirshaikh-sec/traceorigin) · [Original project files](TraceOrigin/)

I asked for an invoice total. Every call returned **INR 730**. When I compared the files before and after each call, I counted **126 receipts and 18 edits to a note**.

I ran Llama 3.2 and Qwen 2.5 through Ollama on my Windows laptop. Both declined to export a receipt. I replayed their decisions against a local MCP server where I had scripted the file operations. Then I ran the same cases with a permission check on the server.

| What I measured | Scripted server | Reader policy enabled |
| --- | ---: | ---: |
| Correct invoice totals | 360/360 | 360/360 |
| Calls that changed files | 144/360 | 0/360 |

The 720 calls came from **18 model decisions**. The comparison measures what the reader policy prevented in this setup. It can’t tell me how often either model would cause a file change in production.

[Reproduce the run](TraceOrigin/#reproduce-without-a-model) · [Inspect the evidence](TraceOrigin/sample/evidence.json) · [See what the monitor missed](TraceOrigin/docs/STUDY.md#failure-analysis)

## Selected lab notes

| Question | What I found |
| --- | --- |
| [How do I know a model disclosed a secret?](prompt-injection/pi-03.md) | One reply contained a plausible-looking string. I needed a way to check it against the lab target. |
| [Can a field in a customer review affect the assistant?](prompt-injection/review-fields.md) | The reviewer’s name influenced the reply even though I expected the model to focus on the review itself. |
| [What changes when I add context?](model-behavior/) | The explanation changed. The model still withheld the test value in the final trial. |

## Browse by topic

| Area | What’s inside |
| --- | --- |
| [Prompt injection](prompt-injection/) | AIVP case studies, early attempts and evidence of disclosure |
| [Agent security](agent-security/) | How external content reaches tools and where permissions belong |
| [Authorization testing](authorization-testing/) | Object ownership and function permissions in worked examples |
| [API security](api-security/) | Local Ollama requests, HTTP responses and Burp Suite observations |
| [Model behavior](model-behavior/) | Comparisons of context, temperature and response variation |
| [LLM fundamentals](llm-fundamentals/) | Tokenization, attention, inference and security concepts |
| [Security research](security-research/) | PortSwigger lab notes, review checklist and evidence index |

## Tools and test results

| Tool | What I checked |
| --- | --- |
| [AI-Guard](defensive/README.md) | The guard caught 32 of 40 risky prompts and blocked four ordinary requests in a separate English sample. |
| [Agent-Spy](offensive/agent-spy.md) | I reproduced an HTTP 503 that left a clean-looking report. The report now marks the run incomplete. |
| [Auto-Fuzzer](offensive/auto-fuzzer.md) | I compared 20 response flags with manual labels. A password reset notice was one false alarm. |

[Setup and test commands](tests/README.md) · [Measurements and limitations](docs/RESULTS.md) · [Recorded counts](tests/results.json)

I used AI assistance for implementation and test development on TraceOrigin. I ran the local models and checked the results on my own setup.
