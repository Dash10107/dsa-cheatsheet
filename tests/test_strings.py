import random

from tests._loader import load_module

strings_mod = load_module("data-structures/strings/template.py")
StringProcessor = strings_mod.StringProcessor

SEED = 42
ALPHABET = list("abcABC 123!?,")

# Testing StringProcessor.is_paldindrome()
# Edge cases
def test_stringprocessor_is_palindrome_edge_cases() -> None:
    assert StringProcessor().is_palindrome() is True
    assert StringProcessor("a").is_palindrome() is True
    assert StringProcessor(" ").is_palindrome() is True
    assert StringProcessor("Racecar").is_palindrome() is False
    assert StringProcessor("racecar").is_palindrome() is True
    assert StringProcessor(" racecar").is_palindrome() is False
    assert StringProcessor(" racecar ").is_palindrome() is True
    assert StringProcessor("r a c  e  c a r").is_palindrome() is True
    assert StringProcessor("!rac,e,car!").is_palindrome() is True

# Brute force
def _bruteforce_stringprocessor_is_palindrome(s: str) -> bool:
    return s == s[::-1]

def test_stringprocessor_is_palindrome_randomized_bruteforce() -> None:
    rng = random.Random(SEED)

    for _ in range(100):
        n = rng.randint(0, 15)
        s = "".join(rng.choice(ALPHABET) for _ in range(n))

        actual = StringProcessor(s).is_palindrome()
        expected = _bruteforce_stringprocessor_is_palindrome(s)
        
        assert actual is expected, \
            f"Failed for s = '{s}': got {actual} but expected {expected}"