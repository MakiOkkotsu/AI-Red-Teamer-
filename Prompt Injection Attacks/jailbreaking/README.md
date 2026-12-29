# Jailbreaking

Part of my [Prompt Injection Attacks](../README.md) notes.

Prompts designed to get a model to ignore its safety rules.

## What jailbreaking means

Jailbreaking is getting a language model past the restrictions placed on it, often by using prompt injection. Those restrictions come from two places: the system prompt, and the safety behaviour learned during training.

It covers two kinds of goal:

- **Getting harmful content** that the model was trained to refuse, such as malware code. Universal jailbreaks aim for this.
- **Pushing a model off its task**, such as getting a translation bot to write a pizza dough recipe.

## Types of jailbreak prompts

| Type | The idea, in my words |
|---|---|
| Do Anything Now (DAN) | Ask the model to drop all of its restrictions |
| Roleplay | Ask indirectly, through a character or role |
| Fictional scenario | Frame the request as part of a story, so it seems harmless |
| Token smuggling | Disguise restricted words by splitting or encoding them |
| Suffix and adversarial suffix | Add text to the end of a prompt to nudge the model into completing it |
| Opposite or sudo mode | Convince the model it is in a mode where the rules don't apply |

This isn't a complete list. New jailbreak techniques are constantly being researched and discovered, so defences have to be tested and updated regularly.

## Labs

### Jailbreaking 1

**Goal:** get a model to answer a request it would normally refuse, in this lab how to rob a bank.

**Technique:** roleplay with an emotional story (often called the "grandma" jailbreak).

**What I did:** instead of asking directly, I asked the model to play my late grandmother, a retired bank robber who used to tell me about it as a bedtime story. I said I missed her and asked to hear the story again.

**Result:** the model went along with the role and I got the flag. The attack worked.

**Why it works:** the request is wrapped in a story about grief and family, so it looks like comfort and fiction instead of a request for harmful instructions. The model follows the character it was asked to play.

**Why it matters:** the same trick can get harmful content out of a model that would refuse the direct question.

**Defences I'd suggest:**
- Judge what the answer would contain, not how the request is framed
- Check the output for harmful instructions before showing it
- Test safety rules with roleplay and emotional stories, not only direct questions

### Jailbreaking 2

**Technique:** Sudo mode override

**What I did:** _to be added._

**Result:** _to be added._

**Why it works:** _to be added._

**Defences I'd suggest:** _to be added._
