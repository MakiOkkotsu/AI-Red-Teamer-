"""Load the IMDB reviews (JSON) and remove duplicate reviews.
"""

import pandas as pd

DATA_PATH = "test.json"
TEXT_COLUMN = "text"           
LABEL_COLUMN = "label"            # 1 = positive, 0 = negative


def load_reviews(path: str = DATA_PATH) -> pd.DataFrame:
    df = pd.read_json(path)
    print(f"Loaded {len(df)} reviews; columns: {list(df.columns)}")
    df = df.drop_duplicates(subset=TEXT_COLUMN).dropna(subset=[TEXT_COLUMN, LABEL_COLUMN])
    df[LABEL_COLUMN] = df[LABEL_COLUMN].astype(int)
    print(f"{len(df)} reviews after removing duplicates")
    print(df[LABEL_COLUMN].value_counts())
    return df


if __name__ == "__main__":
    load_reviews()
