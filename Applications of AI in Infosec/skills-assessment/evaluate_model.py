"""Score the sentiment model on held-out reviews."""

from sklearn.metrics import accuracy_score, classification_report, f1_score


def evaluate(model, X, y):
    pred = model.predict(X)
    print(f"Accuracy: {accuracy_score(y, pred):.4f}")
    print(f"F1:       {f1_score(y, pred):.4f}")
    print(classification_report(y, pred, target_names=["negative", "positive"]))
