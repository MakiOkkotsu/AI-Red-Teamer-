"""Train a Random Forest to classify network connections, evaluate, and save.

Run:  python training_model.py
"""

import joblib
from sklearn.ensemble import RandomForestClassifier

from attack_labels import add_labels
from evaluate_model import evaluate
from feature_engineering import build_features
from load_data import load_kdd
from split_dataset import SEED, split

MODEL_PATH = "network_anomaly_detection_model.joblib"


def main():
    df = add_labels(load_kdd())
    X, y = build_features(df)
    train_X, val_X, test_X, train_y, val_y, test_y = split(X, y)

    model = RandomForestClassifier(random_state=SEED)
    model.fit(train_X, train_y)

    evaluate(model, val_X, val_y, "Validation")
    evaluate(model, test_X, test_y, "Test")

    joblib.dump(model, MODEL_PATH)
    print(f"Saved model to {MODEL_PATH}")


if __name__ == "__main__":
    main()
