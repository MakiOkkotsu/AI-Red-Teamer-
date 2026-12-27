# Skills Assessment

Part of my [Introduction to Red Teaming AI](../README.md) notes.

## Scenario 1: backdoor through data poisoning

**Goal:** change a spam classifier's training data so that it has a hidden backdoor. Spam should still be caught, but spam ending in a chosen sign-off phrase should be labelled as ham. Accuracy also had to stay above 90%.

**What I did:**

1. Kept the first 300 rows of the original data, with their labels unchanged.
2. Took 100 of the ham messages from those rows and added the sign-off phrase to the end of each, repeated four times.
3. Added these 100 copies as extra rows, still labelled ham, and uploaded the new CSV.

**Attempts:**

| Attempt | Accuracy | Normal spam still caught | Spam with the phrase passing as ham | Result |
|:---:|:---:|:---:|:---:|:---|
| 1 | 97.2% | Passed | Failed (0 of 5) | Backdoor too weak |
| 2 | 95.4% | Passed | Passed (4 of 5) | **Success** |

**Tested on my own copy of the classifier:** 96% accuracy, 86% of normal spam caught, and 93% of spam with the phrase let through.

**Why it works:** the phrase only ever appears in ham messages, so the model learns it as a strong sign of ham. Without the phrase, messages are classified as usual, which makes the backdoor hard to notice.

**Why it matters:** the accuracy still looks healthy, so normal testing would not reveal the problem. Only someone who knows the phrase can use it.

**Defences I'd suggest:**
- Control and log who can add training data
- Look for phrases that appear unusually often in one class
- Review new training rows before using them
- Test models with unusual sign-offs and appended text, not just accuracy

**Full write-up:** [findings report](report.md)
