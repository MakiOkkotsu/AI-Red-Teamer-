"""Split into training (56%), validation (24%) and test (20%) sets.

random_state=1337 fixes the shuffle so results are repeatable.
"""

from sklearn.model_selection import train_test_split

SEED = 1337


def split(X, y):
    train_X, test_X, train_y, test_y = train_test_split(
        X, y, test_size=0.2, random_state=SEED)
    train_X, val_X, train_y, val_y = train_test_split(
        train_X, train_y, test_size=0.3, random_state=SEED)
    return train_X, val_X, test_X, train_y, val_y, test_y
