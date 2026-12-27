"""Input manipulation (OWASP ML01): change the input so the model gets it wrong.

The attacker adds harmless-looking words to a spam message until the filter
lets it through. The model itself is never touched.
"""

from toy_model import classify, spam_probability, train

PADDING = "see you at lunch tomorrow thanks the meeting notes friday morning".split()


def evade(model, message):
    """Add one word at a time until the message is classified as ham."""
    for word in [None] + PADDING:
        if word:
            message = f"{message} {word}"
        print(f"  {spam_probability(model, message):.2f}  {message}")
        if classify(model, message) == "ham":
            return message
    return None


if __name__ == "__main__":
    print("Spam probability as words are added:")
    result = evade(train(), "claim your free prize now")
    print("Filter bypassed." if result else "Filter held.")
    print("Defences: train on adversarial examples, and don't rely on word counts alone.")
