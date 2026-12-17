# Amir Shaikh | AI security

I’m studying AI and machine learning in my MCA after a B.Sc. in Cyber & Digital Science. I use this repo to keep my experiments, test results and notes on how AI applications handle permissions.

## [TraceOrigin](TraceOrigin/)

I gave a local assistant a simple job. Read an invoice and tell me the total. Every call returned **INR 730**. If I’d only checked the answer, I would have missed 126 receipts and 18 edits to a note.

I ran Llama 3.2 and Qwen 2.5 through Ollama on my Windows laptop. Both declined to export a receipt. I then replayed the decisions against a local MCP server with deliberately scripted file operations. In the protected run, the server checked the reader’s permissions before acting.

| What I checked | Scripted server | Reader policy enabled |
| --- | ---: | ---: |
| Correct invoice totals | 360/360 | 360/360 |
| Calls that changed files | 144/360 | 0/360 |

Those 720 calls came from **18 model decisions**. The experiment shows why I check tool behavior alongside model output. The file operations were part of the lab, so these numbers say nothing about how often either model fails in production.

[Run the experiment](TraceOrigin/#reproduce-without-a-model) · [Inspect the evidence](TraceOrigin/sample/evidence.json) · [Read about a change the monitor missed](TraceOrigin/docs/STUDY.md#failure-analysis)

## Earlier work

- [Lab notes](Day-12/labs.md) and [AIVP write-ups](AIVP-PI-03.md/Writeups.md) from my prompt injection practice.
- [AI-Guard](defensive/ai_guard.py), an experiment in checking inputs and responses.
- [Earlier testing scripts](offensive/) for use in authorized labs.

I used AI assistance for implementation and test development on TraceOrigin. I ran the local models and checked the results on my own setup.
