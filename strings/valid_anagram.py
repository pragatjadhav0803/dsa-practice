"""
Problem: Valid Anagram
Given two strings s and t, return True if t is an anagram of s,
and False otherwise. An anagram uses exactly the same characters
with the same frequencies, just possibly in a different order.

Examples:
    s = "anagram", t = "nagaram" -> True
    s = "rat", t = "car" -> False

Approach (character counting):
    1. If the lengths differ, they cannot be anagrams.
    2. Count how often each character appears in s.
    3. Walk through t, decreasing the count for each character.
       If a character is missing or its count drops below zero,
       t uses a character more times than s has it -> False.
    4. If we finish t without a problem, every count is back to
       zero, so the strings are anagrams.

Why not sorting? Sorting also works, but costs O(n log n) time.
Counting is O(n) because each string is scanned only once.

Complexity:
    Time:  O(n)  - one pass over each string
    Space: O(k)  - k distinct characters (at most the alphabet size;
                   O(1) for a fixed alphabet like lowercase English)
"""


def is_anagram(s: str, t: str) -> bool:
    # Different lengths can never be anagrams of each other.
    if len(s) != len(t):
        return False

    counts = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1

    for ch in t:
        if counts.get(ch, 0) == 0:
            # t needs this character, but s has none left.
            return False
        counts[ch] -= 1

    return True


if __name__ == "__main__":
    # Self-checks
    assert is_anagram("anagram", "nagaram") is True
    assert is_anagram("rat", "car") is False
    assert is_anagram("", "") is True
    assert is_anagram("a", "a") is True
    assert is_anagram("a", "b") is False
    assert is_anagram("listen", "silent") is True
    assert is_anagram("aacc", "ccac") is False
    assert is_anagram("ab", "a") is False
    print("All self-checks passed.")
