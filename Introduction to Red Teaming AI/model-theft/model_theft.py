"""Model theft: a model file is served without any access check.

This is a SIMULATION. Nothing is sent over a network: the "server" is a
dictionary and the model is a few made-up bytes.
"""

import hashlib

FILES = {"/index.html": b"<h1>Demo app</h1>", "/demo-model.bin": b"made-up model weights"}
SECRET_TOKEN = "demo-token"   # made-up value


def unsafe_server(path, token=None):
    return (200, FILES[path]) if path in FILES else (404, b"")


def safe_server(path, token=None):
    if path.endswith(".bin") and token != SECRET_TOKEN:
        return 403, b""
    return unsafe_server(path)


if __name__ == "__main__":
    for name, server in (("Unsafe", unsafe_server), ("Safe", safe_server)):
        status, body = server("/demo-model.bin")
        digest = hashlib.md5(body).hexdigest() if status == 200 else "-"
        print(f"{name:6} status {status}  md5 {digest}")
    print("Defence: require authentication, and keep models out of public folders.")
