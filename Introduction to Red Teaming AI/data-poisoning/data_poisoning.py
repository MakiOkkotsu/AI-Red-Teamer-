"""Data poisoning (OWASP ML02): corrupt the training data to change the model.

The attacker slips mislabelled messages into the training set, so a particular
kind of spam is learned as harmless.
"""

from toy_model import TRAINING_DATA, classify, spam_probability, train

TARGET = "claim your free prize now"
POISON = ("ham", "claim your free prize")


def show(name, model):
    print(f"{name:22} {classify(model, TARGET):4}  spam probability {spam_probability(model, TARGET):.2f}")


if __name__ == "__main__":
    show("Clean model", train())
    for copies in (2, 5, 10):
        show(f"{copies} poisoned messages", train(TRAINING_DATA + [POISON] * copies))
    print("Defences: control who can add training data, and review it before training.")
