import random

from tests._loader import load_module

strings_mod = load_module("data-structures/strings/template.py")
StringProcessor = strings_mod.StringProcessor

SEED = 42
ALPHABET = list("abcABC 123!?,")
N_RANDOM_ITERATIONS = 100

# StringProcessor.is_paldindrome()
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

def _bruteforce_stringprocessor_is_palindrome(s: str) -> bool:
    return s == s[::-1]

def test_stringprocessor_is_palindrome_bruteforce() -> None:
    rng = random.Random(SEED)

    for _ in range(N_RANDOM_ITERATIONS):
        n = rng.randint(0, 15)
        s = "".join(rng.choice(ALPHABET) for _ in range(n))

        actual = StringProcessor(s).is_palindrome()
        expected = _bruteforce_stringprocessor_is_palindrome(s)
        
        assert actual is expected, \
            f"Failed for s = '{s}': got {actual} but expected {expected}"

# StringProcessor.first_unique_char()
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

def _bruteforce_stringprocessor_first_unique_char(s: str) -> int:
    for i, c in enumerate(s):
        counter = 0
        for ch in s:
            if ch == c:
                counter += 1
        if counter == 1:
            return i
    return -1

def test_stringprocessor_first_unique_char_bruteforce() -> None:
    rng = random.Random(SEED)
    for _ in range(N_RANDOM_ITERATIONS):
        n = rng.randint(0, 15)
        s = "".join(rng.choice(ALPHABET) for _ in range(n))

        actual = StringProcessor(s).first_unique_char()
        expected = _bruteforce_stringprocessor_first_unique_char(s)

        assert actual == expected, \
            f"Failed of s = '{s}': got {actual} but expected {expected}"

# StringProcessor.longest_substring_no_repeat()
def test_stringprocessor_longest_substring_no_repeat_edgecases() -> None:
    assert StringProcessor().longest_substring_no_repeat() == 0
    assert StringProcessor("").longest_substring_no_repeat() == 0
    assert StringProcessor("a").longest_substring_no_repeat() == 1
    assert StringProcessor("aa").longest_substring_no_repeat() == 1
    assert StringProcessor("AaBb").longest_substring_no_repeat() == 4
    assert StringProcessor("Ab bA").longest_substring_no_repeat() == 3
    assert StringProcessor(" !Ab?,").longest_substring_no_repeat() == 6
    assert StringProcessor(" A A.").longest_substring_no_repeat() == 3

def _bruteforce_stringprocessor_longest_substring_no_repeat(s: str) -> int:
    cur_max = 0
    for i in range(len(s)):
        for j in range(i + 1, len(s) + 1):
            substring = s[i:j]
            if len(set(substring)) == len(substring):
                cur_max = max(cur_max, len(substring))
    return cur_max

def test_stringprocessor_longest_substring_no_repeat_bruteforce() -> None:
    rng = random.Random(SEED)
    for _ in range(N_RANDOM_ITERATIONS):
        n = rng.randint(0, 15)
        s = "".join(rng.choice(ALPHABET) for _ in range(n))

        actual = StringProcessor(s).longest_substring_no_repeat()
        expected = _bruteforce_stringprocessor_longest_substring_no_repeat(s)

        assert actual == expected, \
            f"Failed with s = '{s}': Got {actual} but expected {expected}"