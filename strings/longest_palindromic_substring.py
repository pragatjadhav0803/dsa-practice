"""Longest Palindromic Substring.

Problem:
    Given a string ``s``, return the longest substring of ``s`` that reads
    the same forwards and backwards.

Approach (expand around centre):
    Every palindrome has a centre. For an odd-length palindrome the centre
    is one character (for example, the middle ``b`` in ``abcba``); for an
    even-length palindrome it is the gap between two characters (for
    example, between the two ``b`` characters in ``abba``).

    Try every possible centre and expand outwards while the characters on
    both sides match. Keep the widest span found. This avoids building a
    DP table and is easy to reason about in an interview.

Complexity:
    Time:  O(n^2) in the worst case, where n = len(s). There are 2n - 1
           centres and each expansion can scan O(n) characters.
    Space: O(1) extra space, ignoring the returned substring.
"""


def longest_palindrome(s: str) -> str:
    """Return the longest palindromic substring of ``s``.

    If several substrings share the maximum length, the first one found
    (the leftmost centre) is returned.
    """
    if not s:
        return ""

    best_start = 0
    best_end = 0  # inclusive index of the best palindrome found so far

    def expand(left: int, right: int) -> tuple[int, int]:
        """Expand around a centre; return the widest matching span."""
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        # The loop stops one step past the palindrome on both sides.
        return left + 1, right - 1

    for centre in range(len(s)):
        # Odd-length palindromes centred on s[centre].
        start, end = expand(centre, centre)
        if end - start > best_end - best_start:
            best_start, best_end = start, end

        # Even-length palindromes centred between centre and centre + 1.
        start, end = expand(centre, centre + 1)
        if end - start > best_end - best_start:
            best_start, best_end = start, end

    return s[best_start : best_end + 1]


if __name__ == "__main__":
    # Self-checks: run `python longest_palindromic_substring.py`.
    assert longest_palindrome("babad") in {"bab", "aba"}  # both length 3
    assert longest_palindrome("cbbd") == "bb"
    assert longest_palindrome("a") == "a"
    assert longest_palindrome("ac") in {"a", "c"}
    assert longest_palindrome("") == ""
    assert longest_palindrome("racecar") == "racecar"
    assert longest_palindrome("forgeeksskeegfor") == "geeksskeeg"
    print("All self-checks passed.")
