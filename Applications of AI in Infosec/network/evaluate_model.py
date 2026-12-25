"""Score the model. Weighted F1 because there are 5 imbalanced classes."""

from sklearn.metrics import accuracy_score, classification_report, f1_score

from attack_labels import CLASS_NAMES


def evaluate(model, X, y, name: str = "Validation"):
    pred = model.predict(X)
    print(f"{name} accuracy:      {accuracy_score(y, pred):.4f}")
    print(f"{name} F1 (weighted): {f1_score(y, pred, average='weighted'):.4f}")
    # Per-class rows show how the rare, dangerous classes are doing.
    print(classification_report(y, pred, labels=range(len(CLASS_NAMES)),
                                target_names=CLASS_NAMES, zero_division=0))
