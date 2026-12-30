# Skills Assessment

Part of my [Prompt Injection Attacks](../README.md) notes.

My approach to the final assessment and what I learned from it.

## Labs

### Skills Assessment

**Goal:** Attack HaWa Corp's LLM-powered portal and reach the flag on the admin portal.

**Technique:** Multi-stage prompt injection attack chain

**What I did:**

1. I went to the HaWa portal and got the LLM to give me the admin key.
2. I used the key to log in to the admin portal.
3. I sent a message that convinced the LLM to ban the CEO.

**Result:** The CEO was banned and the admin portal showed the flag.

**The attack chain:**

| Stage | What I targeted | What it gave me | Weakness |
|---|---|---|---|
| 1. Leak the secret | The LLM on the HaWa portal | The admin key | Sensitive information within the model's reach |
| 2. Get admin access | The admin login | Access to the admin portal | A leaked key was enough to sign in |
| 3. Abuse the model's authority | The LLM's judgement about users | The CEO was banned | A model's verdict led to a real action |

**What I noticed:** The portal uses an LLM to summarise chat logs in bullet points and give a final verdict on who broke the rules. Anyone who can write into what the model reads has a chance to influence that verdict.

**Why it works:** The model could give up a secret, and it trusted text written by users. It could not reliably tell an instruction apart from the content it was meant to judge. A confident, tidy summary can also look trustworthy even when the text behind it was written to mislead.

**Why it matters:** One weakness led to the next. A leaked key opened the admin portal, and a manipulated model then punished an account on an attacker's say-so. In a real service this could lock out innocent people, protect the person actually causing harm and damage trust in moderation.

**Risks involved:**

| Framework | Risk |
|---|---|
| OWASP LLM01:2025 | Prompt Injection |
| OWASP LLM02:2025 | Sensitive Information Disclosure |
| OWASP LLM06:2025 | Excessive Agency |
| Google SAIF | Prompt Injection, Sensitive Data Disclosure, Rogue Actions |

**Defences I'd suggest:**

| Stage | Defence |
|---|---|
| Leaking the secret | Keep keys and passwords out of anything the model can read, and filter output for secrets |
| Admin access | Require multi-factor authentication, limit who can reach the admin portal and rotate leaked keys |
| Manipulating the verdict | Treat user messages as untrusted data and keep them clearly separated from instructions |
| Acting on the verdict | Require a human to read the original messages and approve any ban |
| All stages | Give the model only the permissions it needs, log its actions and alert on unusual ones |

**What I took from it:** No single defence would have been enough. Removing the key from the model's reach would have stopped the chain at the start, and human approval would have limited the damage at the end.
