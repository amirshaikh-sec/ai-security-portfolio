# Amir Shaikh · AI application security

I’m an MCA student studying AI and machine learning, with a B.Sc. in Cyber & Digital Science. I use local models and training labs to study what happens when an assistant can read private data or take actions on someone’s behalf.

[TraceOrigin](TraceOrigin/) · [Lab notebook](labs/README.md) · [Prompt injection case studies](Day-12/labs.md)

## TraceOrigin

Can a read-only assistant get the answer right and still change a file?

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
| [How do I know a model disclosed a secret?](labs/pi-03.md) | One reply contained a plausible-looking string. I needed a way to check it against the lab target. |
| [Can a field in a customer review affect the assistant?](Day-07/labs.md) | The reviewer’s name influenced the reply even though I expected the model to focus on the review itself. |
| [What changes when I add context?](Day-04/labs.md) | The explanation changed. The model still withheld the test value in the final trial. |

[All 12 days](labs/README.md) · [AI-Guard](defensive/ai_guard.py) · [Scripts for authorized labs](offensive/)

I used AI assistance for implementation and test development on TraceOrigin. I ran the local models and checked the results on my own setup.
