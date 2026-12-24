"""Load the saved model and classify a few new messages.

Run after training:  python test_predictions.py
"""

import joblib

from preprocess_text import clean
from training_model import MODEL_PATH

SAMPLES = [
    "Congratulations! You've won a $1000 gift card. Call now!",
    "Hey, are we still on for lunch tomorrow?",
]


def main():
    model = joblib.load(MODEL_PATH)  # only load model files you trust
    # New text must go through the same clean() used in training.
    predictions = model.predict([clean(m) for m in SAMPLES])
    for message, pred in zip(SAMPLES, predictions):
        print(f"{'SPAM' if pred == 1 else 'ham ':4}  {message}")


if __name__ == "__main__":
    main()
