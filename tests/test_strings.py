from tests._loader import load_module

strings_mod = load_module("data-structures/strings/template.py")
StringProcessor = strings_mod.StringProcessor

def test_StringProcessor_is_palindrome_edge_cases() -> None:
    # Empty strings
    assert StringProcessor().is_palindrome() is True
    assert StringProcessor("a").is_palindrome() is True
    assert StringProcessor(" ").is_palindrome() is True
    assert StringProcessor("Racecar").is_palindrome() is False
    assert StringProcessor("racecar").is_palindrome() is True
    assert StringProcessor(" racecar").is_palindrome() is False
    assert StringProcessor(" racecar ").is_palindrome() is True
    assert StringProcessor("r a c  e  c a r").is_palindrome() is True
    assert StringProcessor("!rac,e,car!").is_palindrome() is True