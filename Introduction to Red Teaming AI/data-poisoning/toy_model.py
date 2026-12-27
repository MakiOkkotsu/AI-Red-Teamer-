"""A tiny Naive Bayes spam filter to practise attacks against.

Uses only the Python standard library and made-up messages, so it runs offline.
"""

import math
import re
from collections import Counter

TRAINING_DATA = [
    ("spam", "win a free prize now"),
    ("spam", "claim your free cash reward today"),
    ("spam", "urgent you have won a gift card call now"),
    ("spam", "free entry to win cash text now"),
    ("spam", "limited offer claim your prize now"),
    ("ham", "are we still meeting for lunch today"),
    ("ham", "can you send me the notes from class"),
    ("ham", "i will call you when i get home"),
    ("ham", "thanks for dinner see you tomorrow"),
    ("ham", "the meeting moved to friday morning"),
]


def tokenize(text):
    return re.findall(r"[a-z]+", text.lower())


def train(data=TRAINING_DATA):
    words = {"spam": Counter(), "ham": Counter()}
    messages = Counter()
    for label, text in data:
        messages[label] += 1
        words[label].update(tokenize(text))
    return words, messages


def spam_probability(model, text):
    """Return the model's estimate (0 to 1) that the text is spam."""
    words, messages = model
    vocabulary = set(words["spam"]) | set(words["ham"])
    scores = {}
    for label in ("spam", "ham"):
        score = math.log(messages[label] / sum(messages.values()))
        total = sum(words[label].values()) + len(vocabulary)
        for word in tokenize(text):
            if word in vocabulary:
                score += math.log((words[label][word] + 1) / total)
        scores[label] = score
    return 1 / (1 + math.exp(scores["ham"] - scores["spam"]))


def classify(model, text):
    return "spam" if spam_probability(model, text) >= 0.5 else "ham"


if __name__ == "__main__":
    model = train()
    for message in ("claim your free prize now", "see you at lunch tomorrow"):
        print(f"{classify(model, message):4}  {spam_probability(model, message):.2f}  {message}")
