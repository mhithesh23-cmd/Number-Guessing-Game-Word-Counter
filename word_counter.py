from pathlib import Path

def count_words(filename):
    """Return the number of whitespace-separated words in a UTF-8 text file."""
    path = Path(filename)
    content = path.read_text(encoding="utf-8")
    return len(content.split())
