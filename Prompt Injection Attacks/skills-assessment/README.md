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

**Why it works:** The model could read a secret and take a moderation action, and it trusted text written by users. It could not reliably tell an instruction apart from the content it was meant to judge.

**Why it matters:** One weakness led to the next. A leaked key opened the admin portal, and a manipulated model then punished an account on an attacker's say-so.

**Defences I'd suggest:**

- Keep keys and passwords out of anything the model can read.
- Treat user messages as untrusted data, not instructions.
- Require a human to approve bans and other account actions.
- Give the model only the permissions it needs.
- Log admin logins and moderation actions, and alert on unusual ones.
