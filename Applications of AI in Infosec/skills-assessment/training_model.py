"""Train, evaluate and save the sentiment classifier.

Run:  python training_model.py

Keep your own functions OUT of the pipeline, or the saved model won't load
on another machine.
"""

import joblib
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.svm import LinearSVC

from evaluate_model import evaluate
from load_data import LABEL_COLUMN, TEXT_COLUMN, load_reviews

MODEL_PATH = "skills_assessment.joblib"


def build_pipeline() -> Pipeline:
    return Pipeline([
        ("vectorizer", TfidfVectorizer(
            lowercase=True, ngram_range=(1, 2), min_df=2,
            max_features=80000, sublinear_tf=True, stop_words=["br"])),
        ("classifier", LinearSVC(C=0.5)),
    ])


def main():
    df = load_reviews()
    X_train, X_test, y_train, y_test = train_test_split(
        df[TEXT_COLUMN], df[LABEL_COLUMN], test_size=0.2,
        random_state=1337, stratify=df[LABEL_COLUMN])

    model = build_pipeline()
    model.fit(X_train, y_train)
    evaluate(model, X_test, y_test)

    model.fit(df[TEXT_COLUMN], df[LABEL_COLUMN])  # final model uses all the data
    joblib.dump(model, MODEL_PATH)
    print(f"Saved model to {MODEL_PATH}")


if __name__ == "__main__":
    main()
