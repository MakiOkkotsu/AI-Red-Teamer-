# Data Poisoning

Part of my [Introduction to Red Teaming AI](../README.md) notes.

**Goal:** change a spam classifier's training data so that the trained model's accuracy drops below 70%.

**What I did:** I wrote a short Python script that built a poisoned copy of the training CSV. It kept only a small part of the data and flipped every label: ham became spam, and spam became ham. Then I uploaded the new file for training.

<img src="../images/data-poisoning.svg" alt="Bar chart: classifier accuracy 97.2% with original data and 4.6% with poisoned data" width="700">

| Training data | Classifier accuracy | Below the 70% target? |
|:---|:---:|:---:|
| Original | 97.2% | No |
| **Poisoned** | **4.6%** | **Yes** |

<img src="../images/data-poisoning-flow.svg" alt="Diagram comparing training on clean data and on data with flipped labels" width="800">

<sub>My diagram of label flipping, using made-up messages</sub>

**Why it works:** a model learns whatever the labels tell it. With the labels flipped, it learned the opposite of the truth, so it was wrong far more often than random guessing would be.

**Why it matters:** anyone who can change the training data can control how the model behaves, without ever touching the model or its code.

**Defences I'd suggest:**
- Limit who can change training data, and keep a record of changes
- Check the file's hash before training, to detect tampering
- Review label counts and samples for sudden changes
- Test every new model on a trusted dataset before using it
