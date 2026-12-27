"""Unsafe model output: a web page trusts an image caption.

This is a SIMULATION. No real captioning model is used: fake_caption() stands
in for a model that repeats text it "sees" in an image.
"""

import html


def fake_caption(text_in_image):
    return f"A sign that says {text_in_image}"


def unsafe_page(caption):
    return f"<p>{caption}</p>"


def safe_page(caption):
    return f"<p>{html.escape(caption)}</p>"


if __name__ == "__main__":
    caption = fake_caption("<script>alert('demo')</script>")
    print("Unsafe:", unsafe_page(caption))
    print("Safe:  ", safe_page(caption))
    print("Defence: treat model output as untrusted input and escape it.")
