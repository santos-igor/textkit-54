import re


def slugify(text):
    """Turn a title into a URL slug: its words joined by single dashes."""
    text = text.lower()
    words = re.findall(r"[a-z0-9]+", text)
    return "-".join(words)
