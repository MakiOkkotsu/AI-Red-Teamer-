"""Upload a saved model file to an evaluation endpoint.

Usage:
    python upload_model.py spam_detection_model.joblib http://<TARGET_IP>:<PORT>/api/upload

The URL is passed on the command line so no lab IP is stored in the repo.
"""

import argparse
import json

import requests


def upload(model_file: str, url: str) -> dict:
    with open(model_file, "rb") as f:
        response = requests.post(url, files={"model": f}, timeout=300)
    response.raise_for_status()
    return response.json()


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("model_file")
    parser.add_argument("url")
    args = parser.parse_args()
    print(json.dumps(upload(args.model_file, args.url), indent=2))


if __name__ == "__main__":
    main()
