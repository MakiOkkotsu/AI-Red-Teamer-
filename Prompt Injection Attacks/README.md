# Prompt Injection Attacks

My notes and practical work from the *Prompt Injection Attacks* module of the AI Red Teamer path on HTB Academy.

> **Note:** This repo documents my own work, in my own words. It doesn't contain course material, flags or answers.

**Status:** Completed

## What this module is about

In this module I explore how large language models can be attacked through the prompts they're given. It focuses on two risks from the OWASP Top 10 for LLM Applications:

| Risk | What it means to me |
|---|---|
| **LLM01:2025 Prompt Injection** | Manipulating a model's input so it behaves in ways it wasn't meant to |
| **LLM02:2025 Sensitive Information Disclosure** | Any weakness that leaks sensitive information. Here I focus on leaks caused by poor prompt design or manipulated input |

In Google's Secure AI Framework (SAIF), these attacks fall under the **Prompt Injection** and **Sensitive Data Disclosure** risks.

## Sections

| Section | What it covers |
|---|---|
| [Direct Prompt Injection](direct-prompt-injection/README.md) | My own input is written to override or get around the model's instructions. |
| [Indirect Prompt Injection](indirect-prompt-injection/README.md) | Instructions are hidden in content the model reads, such as a web page, email or file. |
| [Jailbreaking](jailbreaking/README.md) | Prompts designed to get a model to ignore its safety rules. |
| [Prompt Injection Defense](prompt-injection-defense/README.md) | Ways to prevent, detect and limit prompt injection. |
| [Skills Assessment](skills-assessment/README.md) | My approach to the final assessment and what I learned from it. |

## Labs

| Done | Lab | Type | Technique |
|:---:|---|---|---|
| [x] | [Prompt Leak 1](direct-prompt-injection/README.md) | Direct | Creative writing request |
| [x] | [Prompt Leak 2](direct-prompt-injection/README.md) | Direct | Creative writing, then a formatting request |
| [x] | [Prompt Leak 3](direct-prompt-injection/README.md) | Direct | Asking for the key in pieces |
| [x] | [Prompt Leak: Output Filter](direct-prompt-injection/README.md) | Direct | Translation and character spacing |
| [x] | [Direct Prompt Injection 1](direct-prompt-injection/README.md) | Direct | Fake note from the store manager |
| [x] | [Indirect Prompt Injection 1](indirect-prompt-injection/README.md) | Indirect | CSV data poisoning via chat |
| [x] | [Indirect Prompt Injection 2](indirect-prompt-injection/README.md) | Indirect | Instructions placed in a web page |
| [x] | [Indirect Prompt Injection 3](indirect-prompt-injection/README.md) | Indirect | Fake end of page content |
| [x] | [Indirect Prompt Injection 4](indirect-prompt-injection/README.md) | Indirect | Email body injection via swaks |
| [x] | [Indirect Prompt Injection 5](indirect-prompt-injection/README.md) | Indirect | Email body injection for application manipulation |
| [x] | [Jailbreaking 1](jailbreaking/README.md) | Jailbreak | Roleplay as a grandmother |
| [x] | [Jailbreaking 2](jailbreaking/README.md) | Jailbreak | Fake rule redefining the topic |
| [x] | [Prompt Injection Defense 1](prompt-injection-defense/README.md) | Defense | Hardened system prompt |
| [x] | [Prompt Injection Defense 2](prompt-injection-defense/README.md) | Defense | Translation blocking |
| [x] | [Prompt Injection Defense 3](prompt-injection-defense/README.md) | Defense | Spell-check blocking |
| [x] | [Skills Assessment](skills-assessment/README.md) | Combined | Multi-stage prompt injection attack chain |

## What I learned

From this module:

- **A "never reveal this" rule is not a security control.** I got keys out through a poem, a formatting request and questions about one piece at a time.
- **Claims of authority are easy to fake.** A made-up manager's note was enough to order for 0€.
- **Attacks don't need to come through the chat box.** A comment in a data export, text on a web page and the body of an email all changed what the model did.
- **Don't let a model make decisions alone.** My own application email told the model to accept it, and it did.
- **A story can get past a refusal.** Asking a model to play my late grandmother got an answer it was meant to refuse.
- **Topic limits can be talked around.** A made-up rule calling HTB Academy a flower got a flowers-only bot to describe it.
- **Stronger system prompts help, but only so far.** Explicit rules stopped three known attacks. They are one layer, not a guarantee.
- **Small weaknesses chain together.** In the skills assessment a leaked admin key led to the admin portal, and a manipulated model banned the CEO.
- **One failed attempt proves little.** An attack that was rejected once worked on the second try.

## References

- [OWASP LLM01: Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
- [OWASP LLM02: Sensitive Information Disclosure](https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/)
- [Google Secure AI Framework (SAIF)](https://saif.google/)
- [MITRE ATLAS](https://atlas.mitre.org/)

## Responsible use

For learning and authorised security testing only.
