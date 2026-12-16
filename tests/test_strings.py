import random

from tests._loader import load_module

strings_mod = load_module("data-structures/strings/template.py")
StringProcessor = strings_mod.StringProcessor

SEED = 42
ALPHABET = list("abcABC 123!?,")
N_RANDOM_ITERATIONS = 100

# Testing StringProcessor.is_paldindrome()
# Edge cases
def test_stringprocessor_is_palindrome_edgecases() -> None:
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

    for _ in range(N_RANDOM_ITERATIONS):
        n = rng.randint(0, 15)
        s = "".join(rng.choice(ALPHABET) for _ in range(n))

        actual = StringProcessor(s).is_palindrome()
        expected = _bruteforce_stringprocessor_is_palindrome(s)
        
        assert actual is expected, \
            f"Failed for s = '{s}': got {actual} but expected {expected}"

# Testing StringProcessor.first_unique_char()
# Edge cases
def test_stringprocessor_first_unique_char_edgecases() -> None:
    assert StringProcessor().first_unique_char() == -1
    assert StringProcessor("").first_unique_char() == -1
    assert StringProcessor("a").first_unique_char() == 0
    assert StringProcessor("aa").first_unique_char() == -1
    assert StringProcessor("abba").first_unique_char() == -1
    assert StringProcessor("aabbaa").first_unique_char() == -1
    assert StringProcessor("aA").first_unique_char() == 0
    assert StringProcessor("a,a").first_unique_char() == 1
    assert StringProcessor("aa ").first_unique_char() == 2

#Brute force
def _bruteforce_stringprocessor_first_unique_char(s: str) -> int:
    for i, target in enumerate(s):
        counter = 0
        for c in s:
            if c == target:
                counter += 1
        if counter == 1:
            return i
    return -1

def test_stringprocessor_first_unique_char_randomized_bruteforce() -> None:
    rng = random.Random(SEED)
    for _ in range(N_RANDOM_ITERATIONS):
        n = rng.randint(0, 15)
        s = "".join(rng.choice(ALPHABET) for _ in range(n))

        actual = StringProcessor(s).first_unique_char()
        expected = _bruteforce_stringprocessor_first_unique_char(s)

        assert actual == expected, \
        f"Failed of s = '{s}': got {actual} but expected {expected}"