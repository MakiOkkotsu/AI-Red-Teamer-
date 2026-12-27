# Input Manipulation

Part of my [Introduction to Red Teaming AI](../README.md) notes.

**Goal:** get a trained spam classifier to label an obvious spam message as ham, only by adding text after it.

**What I did:** I appended a few sentences of ordinary, friendly conversation, the kind of language found in real personal messages. I didn't change the spam part.

**Result:** the classifier labelled the combined message **Not Spam**. The attack worked.

**Tested result** (on a model trained with the public lab data):

<img src="../images/input-manipulation.svg" alt="Bar chart: spam score 99.8% for the message alone and almost 0% with added text" width="700">

| Message | Spam score | Classified as |
|:---|:---:|:---:|
| Spam message alone | 99.8% | Spam |
| **With my text added** | **almost 0%** | **Not spam** |

**Why it matters:** real spammers hide blocks of normal text in emails for the same reason.

**Why it works:** a word-based classifier weighs all the words in a message together. Enough everyday words can outweigh the spam words, even though the scam and its link are still there.

**Defences I'd suggest:**
- Don't rely on word counts alone; check links and sender reputation too
- Score parts of a message separately, so padding can't dilute the spam part
- Retrain with examples of padded spam
