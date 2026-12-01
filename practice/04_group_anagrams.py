"""Group Anagrams (medium)

A list of lowercase words. Put the words that are anagrams of each other (Valid Anagram) into the same group.
Return the list of groups. The order of the groups, and of the words inside a group, does not matter.

    ["eat", "tea", "tan", "ate", "nat", "bat"]  -> [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]

Key question before coding: what could you compute from a word so that all its anagrams give the SAME thing,
and other words give something different? Then: which structure groups items by such a thing?

Run:  python practice/04_group_anagrams.py
"""
from _check import run


def group_anagrams(words: list[str]) -> list[list[str]]:
    raise NotImplementedError


def same_groups(got, want) -> bool:
    return sorted(sorted(g) for g in got) == sorted(sorted(g) for g in want)


if __name__ == "__main__":
    run([
        ("example", lambda: group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]),
         [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]),
        ("one empty word", lambda: group_anagrams([""]), [[""]]),
        ("one word", lambda: group_anagrams(["a"]), [["a"]]),
        ("same letters, different counts are different groups", lambda: group_anagrams(["aab", "abb", "bab"]),
         [["aab"], ["abb", "bab"]]),
        ("repeated word", lambda: group_anagrams(["ab", "ba", "ab"]), [["ab", "ba", "ab"]]),
    ], same=same_groups)
