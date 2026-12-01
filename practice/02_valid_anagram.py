"""Valid Anagram (easy)

Two strings `s` and `t` of lowercase letters. Return True if `t` uses exactly the same letters as `s`, each the same
number of times, just in another order. Otherwise False.

    s="anagram", t="nagaram"  -> True
    s="rat",     t="car"      -> False

Before coding, answer in words: what has to be equal between the two strings for the answer to be True?

Run:  python practice/02_valid_anagram.py
"""
from _check import run


def is_anagram(s: str, t: str) -> bool:
    raise NotImplementedError


if __name__ == "__main__":
    run([
        ("example 1", lambda: is_anagram("anagram", "nagaram"), True),
        ("example 2", lambda: is_anagram("rat", "car"), False),
        ("different lengths", lambda: is_anagram("a", "ab"), False),
        ("same letters, different counts", lambda: is_anagram("aab", "abb"), False),
        ("both empty", lambda: is_anagram("", ""), True),
        ("a word and itself", lambda: is_anagram("listen", "listen"), True),
        ("long (must be fast)", lambda: is_anagram("ab" * 20_000, "ba" * 20_000), True),
    ])
