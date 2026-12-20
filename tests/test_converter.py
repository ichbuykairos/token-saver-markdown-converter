from converter import count_tokens, convert_to_markdown
from pathlib import Path


def test_count_tokens():
    

    assert(2) == count_tokens("Hallo Welt")
    


def test_convert_to_markdown():
    file = Path(__file__).parent / "umsatz.xlsx"
    result = convert_to_markdown(file)
    assert("Produkt") in result