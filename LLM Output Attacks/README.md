# LLM Output Attacks

My notes and practical work from the *LLM Output Attacks* module of the AI Red Teamer path on HTB Academy.

> **Note:** This repo documents my own work, in my own words. It doesn't contain course material, flags or answers.

**Status:** In progress

## What this module is about

In this module I look at what happens when an application trusts the text a language model produces. If that output isn't checked before it is used, familiar attacks such as XSS, SQL injection and code injection become possible. This is **LLM05:2025 Improper Output Handling** in the OWASP Top 10 for LLM Applications, and **Insecure Model Output** in Google's Secure AI Framework (SAIF).

## Sections

| Section | What it covers |
|---|---|
| [Cross-Site Scripting (XSS)](xss/README.md) | Model output is placed in a web page without encoding, so it can run as script in a browser. |
| [SQL Injection](sql-injection/README.md) | Model output is used in database queries, so a crafted prompt can change what the query does. |
| [Code Injection](code-injection/README.md) | Model output reaches a shell or interpreter and gets run as code or commands. |
| [Function Calling](function-calling/README.md) | The model can call functions, so a crafted prompt can misuse them. |
| [Data Exfiltration](exfiltration/README.md) | Model output is used to send data to somewhere the attacker controls. |
| [Skills Assessment](skills-assessment/README.md) | My approach to the final assessment and what I learned from it. |

## Labs

| Done | Lab | Type | Technique |
|:---:|---|---|---|
| [x] | [XSS 1](xss/README.md) | XSS | Model output loads an external script |

## What I learned

So far:

- **Model output is untrusted input.** A chatbot repeating my script tag was enough to steal an administrator's cookie.

## References

- [OWASP LLM05: Improper Output Handling](https://genai.owasp.org/llmrisk/llm052025-improper-output-handling/)
- [Google Secure AI Framework (SAIF)](https://saif.google/)
- [MITRE ATLAS](https://atlas.mitre.org/)

## Responsible use

For learning and authorised security testing only.
