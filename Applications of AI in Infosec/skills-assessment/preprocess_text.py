"""Clean review text: strip HTML, lowercase, remove punctuation.

"""

import re

import pandas as pd

from load_data import TEXT_COLUMN


def clean(text: str) -> str:
    text = re.sub(r"<.*?>", " ", text)       # HTML tags like <br />
    text = text.lower()
    text = re.sub(r"[^a-z\s]", " ", text)    # punctuation and digits
    text = re.sub(r"\s+", " ", text).strip()  # collapse extra spaces
    return text


def preprocess(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df[TEXT_COLUMN] = df[TEXT_COLUMN].apply(clean)
    return df
