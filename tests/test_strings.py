import random

from tests._loader import load_module

strings_mod = load_module("data-structures/strings/template.py")
StringProcessor = strings_mod.StringProcessor

SEED = 42
ALPHABET = list("abcABC 123!?,")
N_RANDOM_ITERATIONS = 500

# StringProcessor.is_palindrome()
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
            (f"Failed for s = '{s}': got {actual} but expected {expected}")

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
            (f"Failed of s = '{s}': got {actual} but expected {expected}")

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
            (f"Failed with s = '{s}': Got {actual} but expected {expected}")

# StringProcessor.group_anagrams()
def test_stringprocessor_group_anagrams_edgecases() -> None:
    assert StringProcessor().group_anagrams([]) == []
    assert StringProcessor().group_anagrams([""]) == [[""]]
    assert StringProcessor().group_anagrams(["a"]) == [["a"]]
    assert StringProcessor().group_anagrams(["a", "a"]) == [["a", "a"]]
    assert StringProcessor().group_anagrams(["Aa", "aA"]) == [["Aa", "aA"]]
    assert StringProcessor().group_anagrams(["aba", "aBa"]) == [["aba"], ["aBa"]]
    assert StringProcessor().group_anagrams(["a,b ", "a, b"]) == [["a,b ", "a, b"]]
    assert StringProcessor("foo").group_anagrams(["a,b ", "a, b"]) == [["a,b ", "a, b"]]

def _bruteforce_stringprocessor_group_anagrams(strs: list[str]) -> list[list[str]]:
    groups: list[list[str]] = []
    for word in strs:
        placed = False

        for group in groups:
            ref = group[0]

            if len(ref) == len(word):
                remaining = list(word)
                is_anagram = True

                for c in ref:

                    if c not in remaining:
                        is_anagram = False
                        break
                    remaining.remove(c)

                if is_anagram:
                    group.append(word)
                    placed = True
                    break

        if not placed:
            groups.append([word])

    return groups

def test_stringprocessor_group_anagrams_bruteforce() -> None:
    rng = random.Random(SEED)

    for _ in range(N_RANDOM_ITERATIONS):
        n_strs = rng.randint(0, 15)
        strs = []

        for _ in range(n_strs):
            n = rng.randint(0, 15)
            s = "".join(rng.choice(ALPHABET) for _ in range(n))
            strs.append(s)

        actual = StringProcessor().group_anagrams(strs)
        expected = _bruteforce_stringprocessor_group_anagrams(strs)

        assert actual == expected, \
            (f"Failed for strs = {strs}:\nGot\n{actual}\nbut expected\n{expected}")

# StringProcessor.valid_anagram()
def test_stringprocessor_valid_anagram_edgecases() -> None:
    assert StringProcessor().valid_anagram("", "") is True
    assert StringProcessor().valid_anagram("a", "a") is True
    assert StringProcessor().valid_anagram("a", "aa") is False    
    assert StringProcessor().valid_anagram("aab", "aba") is True
    assert StringProcessor().valid_anagram("Ab", "aB") is False
    assert StringProcessor().valid_anagram("a b", "ab") is False
    assert StringProcessor().valid_anagram("A,b.", ".,bA") is True

def _bruteforce_stringprocessor_valid_anagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    
    remaining = list(t)
    for c in s:
        if c not in remaining:
            return False
        remaining.remove(c)
    return True

def test_stringprocessor_valid_anagram_bruteforce() -> None:
    rng = random.Random(SEED)

    for _ in range(N_RANDOM_ITERATIONS):
        n_s = rng.randint(0, 7)
        n_t = rng.randint(0, 7)

        s = "".join(rng.choice(ALPHABET) for _ in range(n_s))
        t = "".join(rng.choice(ALPHABET) for _ in range(n_t))

        actual = StringProcessor().valid_anagram(s, t)
        expected = _bruteforce_stringprocessor_valid_anagram(s, t)

        assert actual == expected, \
            (f"Failed with s = '{s}' and t ='{t}': Got {actual} but exoected {expected}")

# valid_palindrom()
def test_valid_palindrome_edgecases() -> None:
    assert strings_mod.valid_palindrome("") is True
    assert strings_mod.valid_palindrome("a") is True
    assert strings_mod.valid_palindrome("ab") is False
    assert strings_mod.valid_palindrome("aaabaaa") is True
    assert strings_mod.valid_palindrome("aaabbaaa") is True
    assert strings_mod.valid_palindrome("a a") is True
    assert strings_mod.valid_palindrome("a, a") is False
    assert strings_mod.valid_palindrome("Aa") is False
    assert strings_mod.valid_palindrome("BaB") is True

def _bruteforce_valid_palindrome(s: str) -> bool:
    return s == s[::-1]

def test_valid_palindrome_bruteforce() -> None:
    rng = random.Random(SEED)

    for _ in range(N_RANDOM_ITERATIONS):
        n = rng.randint(0, 15)
        s = "".join(rng.choice(ALPHABET) for _ in range(n))

        actual = strings_mod.valid_palindrome(s)
        expected = _bruteforce_valid_palindrome(s)

        assert actual is expected, \
            (f"Failed with s = '{s}': Got {actual} but expected {expected}")

# first_unique_character()
def test_first_unique_character_edgecases() -> None:
    assert strings_mod.first_unique_character("") == -1
    assert strings_mod.first_unique_character("a") == 0
    assert strings_mod.first_unique_character("aa") == -1
    assert strings_mod.first_unique_character("abba") == -1
    assert strings_mod.first_unique_character("aabbaa") == -1
    assert strings_mod.first_unique_character("aA") == 0
    assert strings_mod.first_unique_character("a,a") == 1
    assert strings_mod.first_unique_character("aa ") == 2

def _bruteforce_first_unique_character(s: str) -> int:
    for i, c in enumerate(s):
        counter = 0
        for ch in s:
            if ch == c:
                counter += 1
        if counter == 1:
            return i
    return -1

def test_first_unique_character_bruteforce() -> None:
    rng = random.Random(SEED)

    for _ in range(N_RANDOM_ITERATIONS):
        n = rng.randint(0, 15)
        s = "".join(rng.choice(ALPHABET) for _ in range(n))

        actual = strings_mod.first_unique_character(s)
        expected = _bruteforce_first_unique_character(s)

        assert actual == expected, \
            (f"Failed with s = '{s}': Got {actual} but expected {expected}")

# longest_substring_without_repeating_characters()
def test_longest_substring_without_repeating_characters_edgecases() -> None:
    assert strings_mod.longest_substring_without_repeating_characters("") == 0
    assert strings_mod.longest_substring_without_repeating_characters("a") == 1
    assert strings_mod.longest_substring_without_repeating_characters("aa") == 1
    assert strings_mod.longest_substring_without_repeating_characters("AaBb") == 4
    assert strings_mod.longest_substring_without_repeating_characters("Ab bA") == 3
    assert strings_mod.longest_substring_without_repeating_characters(" !Ab?,") == 6
    assert strings_mod.longest_substring_without_repeating_characters(" A A.") == 3

def _bruteforce_longest_substring_without_repeating_characters(s: str) -> int:
    cur_max = 0
    for i in range(len(s)):
        for j in range(i + 1, len(s) + 1):
            substring = s[i:j]
            if len(set(substring)) == len(substring):
                cur_max = max(cur_max, len(substring))
    return cur_max

def test_longest_substring_without_repeating_characters_bruteforce() -> None:
    rng = random.Random(SEED)
    for _ in range(N_RANDOM_ITERATIONS):
        n = rng.randint(0, 15)
        s = "".join(rng.choice(ALPHABET) for _ in range(n))

        actual = strings_mod.longest_substring_without_repeating_characters(s)
        expected = _bruteforce_longest_substring_without_repeating_characters(s)

        assert actual == expected, \
            (f"Failed with s = '{s}': Got {actual} but expected {expected}")

# group_anagrams()
def test_group_anagrams_edgecases() -> None:
    assert strings_mod.group_anagrams([]) == []
    assert strings_mod.group_anagrams([""]) == [[""]]
    assert strings_mod.group_anagrams(["a"]) == [["a"]]
    assert strings_mod.group_anagrams(["a", "a"]) == [["a", "a"]]
    assert strings_mod.group_anagrams(["Aa", "aA"]) == [["Aa", "aA"]]
    assert strings_mod.group_anagrams(["aba", "aBa"]) == [["aba"], ["aBa"]]
    assert strings_mod.group_anagrams(["a,b ", "a, b"]) == [["a,b ", "a, b"]]
    assert strings_mod.group_anagrams(["a,b ", "a, b"]) == [["a,b ", "a, b"]]

def _bruteforce_group_anagrams(strs: list[str]) -> list[list[str]]:
    groups: list[list[str]] = []
    for word in strs:
        placed = False

        for group in groups:
            ref = group[0]

            if len(ref) == len(word):
                remaining = list(word)
                is_anagram = True

                for c in ref:

                    if c not in remaining:
                        is_anagram = False
                        break
                    remaining.remove(c)

                if is_anagram:
                    group.append(word)
                    placed = True
                    break

        if not placed:
            groups.append([word])

    return groups

def test_group_anagrams_bruteforce() -> None:
    rng = random.Random(SEED)
    
    for _ in range(N_RANDOM_ITERATIONS):
        n_strs = rng.randint(0, 15)
        strs = []

        for _ in range(n_strs):
            n = rng.randint(0, 15)
            s = "".join(rng.choice(ALPHABET) for _ in range(n))
            strs.append(s)

        actual = strings_mod.group_anagrams(strs)
        expected = _bruteforce_group_anagrams(strs)

        assert actual == expected, \
            (f"Failed for strs = {strs}:\nGot\n{actual}\nbut expected\n{expected}")

# valid_anagram()
def test_valid_anagram_edgecases() -> None:
    assert strings_mod.valid_anagram("", "") is True
    assert strings_mod.valid_anagram("a", "a") is True
    assert strings_mod.valid_anagram("a", "aa") is False    
    assert strings_mod.valid_anagram("aab", "aba") is True
    assert strings_mod.valid_anagram("Ab", "aB") is False
    assert strings_mod.valid_anagram("a b", "ab") is False
    assert strings_mod.valid_anagram("A,b.", ".,bA") is True

def _bruteforce_valid_anagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    
    remaining = list(t)
    for c in s:
        if c not in remaining:
            return False
        remaining.remove(c)
    return True

def test_valid_anagram_bruteforce() -> None:
    rng = random.Random(SEED)
    
    for _ in range(N_RANDOM_ITERATIONS):
        n_s = rng.randint(0, 7)
        n_t = rng.randint(0, 7)

        s = "".join(rng.choice(ALPHABET) for _ in range(n_s))
        t = "".join(rng.choice(ALPHABET) for _ in range(n_t))

        actual = strings_mod.valid_anagram(s, t)
        expected = _bruteforce_valid_anagram(s, t)

        assert actual == expected, \
            (f"Failed with s = '{s}' and t ='{t}': Got {actual} but exoected {expected}")