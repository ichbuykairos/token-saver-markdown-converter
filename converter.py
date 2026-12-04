# Libraries
from pathlib import Path
from markitdown import MarkItDown
import tiktoken

ENCODING=tiktoken.get_encoding("o200k_base")

def convert_to_markdown(path:Path)-> str:
    
    """Convert a file to Markdown text."""

    md = MarkItDown()
    result = md.convert(path)
    
    return result.markdown


def count_tokens(text:str)-> int:
    """Count the tokens in a text."""

    tokens = ENCODING.encode(text)
    return len(tokens)


if __name__ == "__main__":
    file = Path.home() / "projekt/test/kunden.csv"

    text_before = file.read_text(encoding="utf-8")
    text_after = convert_to_markdown(file)

    print("Vorher:", count_tokens(text_before))
    print("Nachher:", count_tokens(text_after))