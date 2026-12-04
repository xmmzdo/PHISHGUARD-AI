import re
import html
import unicodedata


def clean_text(text):
    if not isinstance(text, str):
        return ""

    # Decode HTML entities
    text = html.unescape(text)

    # Normalize Unicode characters
    text = unicodedata.normalize("NFKC", text)

    # Convert text to lowercase
    text = text.lower()

    # Remove HTML tags
    text = re.sub(r"<[^>]+>", " ", text)

    # Normalize multiple spaces and newlines
    text = re.sub(r"\s+", " ", text)

    return text.strip()