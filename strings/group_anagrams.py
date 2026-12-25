"""
Group Anagrams (LeetCode 49)

Problem:
    Given an array of strings `strs`, group the anagrams together.
    You can return the answer in any order.

    Example:
        Input:  strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
        Output: [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]

Approach (hash map with a sorted-letter key):
    Anagrams contain exactly the same letters, so sorting the letters
    of any anagram gives the same string: "eat", "tea" and "ate" all
    become "aet". Use that sorted form as a dictionary key and append
    each original word to the list stored under its key. Words that
    are not anagrams produce different keys, so they land in different
    groups automatically.

    Alternative key: a 26-length tuple of letter counts. That avoids
    sorting and is faster for very long words, at the cost of a bit
    more code. Sorting is simpler and clear for typical word lengths.

Complexity:
    Time:  O(n * k log k) — n words, each of length up to k, and
           sorting one word costs O(k log k).
    Space: O(n * k) — every word is stored once in the result groups.
"""

from collections import defaultdict


def group_anagrams(strs: list[str]) -> list[list[str]]:
    """Return the words in `strs` grouped by anagram equivalence."""
    groups: dict[str, list[str]] = defaultdict(list)

    for word in strs:
        # Canonical key: all anagrams of `word` share this sorted form.
        key = "".join(sorted(word))
        groups[key].append(word)

    return list(groups.values())


if __name__ == "__main__":
    # Self-checks: compare as sets of frozensets, since group order
    # and order inside a group do not matter for correctness.
    def as_set(groups: list[list[str]]) -> set[frozenset[str]]:
        return {frozenset(group) for group in groups}

    assert as_set(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])) == {
        frozenset({"eat", "tea", "ate"}),
        frozenset({"tan", "nat"}),
        frozenset({"bat"}),
    }
    assert group_anagrams([""]) == [[""]]          # single empty string
    assert group_anagrams(["a"]) == [["a"]]        # single character
    assert as_set(group_anagrams(["abc", "bca", "xyz", "zyx"])) == {
        frozenset({"abc", "bca"}),
        frozenset({"xyz", "zyx"}),
    }
    # Repeated identical words are anagrams of each other.
    assert group_anagrams(["ab", "ab"]) == [["ab", "ab"]]

    print("All self-checks passed.")
    print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
