"""Group the specific attack names into 5 classes.

0 = Normal, 1 = DoS, 2 = Probe, 3 = Privilege escalation (U2R), 4 = Access (R2L)

The names must match the dataset character for character, including its
misspellings (e.g. 'loadmdoule'). A "corrected" name would silently send
those rows to class 0 (normal). Check these lists against the course module.
"""

import pandas as pd

DOS_ATTACKS = ["apache2", "back", "land", "neptune", "mailbomb", "pod",
               "processtable", "smurf", "teardrop", "udpstorm", "worm"]
PROBE_ATTACKS = ["ipsweep", "mscan", "nmap", "portsweep", "saint", "satan"]
PRIVILEGE_ATTACKS = ["buffer_overflow", "loadmdoule", "perl", "ps",
                     "rootkit", "sqlattack", "xterm"]
ACCESS_ATTACKS = ["ftp_write", "guess_passwd", "http_tunnel", "imap",
                  "multihop", "named", "phf", "sendmail", "snmpgetattack",
                  "snmpguess", "spy", "warezclient", "warezmaster",
                  "xclock", "xsnoop"]

CLASS_NAMES = ["Normal", "DoS", "Probe", "Privilege", "Access"]


def map_attack(name: str) -> int:
    if name in DOS_ATTACKS:
        return 1
    if name in PROBE_ATTACKS:
        return 2
    if name in PRIVILEGE_ATTACKS:
        return 3
    if name in ACCESS_ATTACKS:
        return 4
    return 0


def add_labels(df: pd.DataFrame) -> pd.DataFrame:
    """Add a binary attack_flag and the 5-class attack_map columns."""
    df = df.copy()
    df["attack_flag"] = (df["attack"] != "normal").astype(int)
    df["attack_map"] = df["attack"].apply(map_attack)
    print(df["attack_map"].value_counts().rename(index=dict(enumerate(CLASS_NAMES))))
    return df
