"""Turn the raw columns into model features.

Text columns (protocol_type, service) are one-hot encoded: one 0/1 column per
value. Numbering them (tcp=1, udp=2...) would wrongly imply an order.
"""

import pandas as pd

CATEGORICAL_FEATURES = ["protocol_type", "service"]

NUMERIC_FEATURES = [
    "duration", "src_bytes", "dst_bytes", "wrong_fragment", "urgent", "hot",
    "num_failed_logins", "num_compromised", "root_shell", "su_attempted",
    "num_root", "num_file_creations", "num_shells", "num_access_files",
    "num_outbound_cmds", "count", "srv_count", "serror_rate",
    "srv_serror_rate", "rerror_rate", "srv_rerror_rate", "same_srv_rate",
    "diff_srv_rate", "srv_diff_host_rate", "dst_host_count",
    "dst_host_srv_count", "dst_host_same_srv_rate", "dst_host_diff_srv_rate",
    "dst_host_same_src_port_rate", "dst_host_srv_diff_host_rate",
    "dst_host_serror_rate", "dst_host_srv_serror_rate",
    "dst_host_rerror_rate", "dst_host_srv_rerror_rate",
]


def build_features(df: pd.DataFrame):
    """Return (features X, 5-class target y)."""
    encoded = pd.get_dummies(df[CATEGORICAL_FEATURES])
    X = encoded.join(df[NUMERIC_FEATURES])
    y = df["attack_map"]
    print(f"Feature matrix: {X.shape[0]} rows x {X.shape[1]} columns")
    return X, y
