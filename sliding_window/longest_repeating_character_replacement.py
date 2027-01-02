"""
Longest Repeating Character Replacement (LeetCode 424)

Problem:
    Given a string s and an integer k, you may replace at most k characters
    in s with any other uppercase English letter. Return the length of the
    longest substring that can be made of a single repeated letter.

Approach (sliding window):
    Grow a window [left, right] over s and count letter frequencies inside
    it. The window can be turned into one repeated letter if the number of
    characters that are NOT the most frequent letter is <= k, i.e.
        (window length) - (max frequency in window) <= k
    If that condition breaks, move `left` forward until it holds again.
    We never need to shrink max_freq when left moves: a stale (too large)
    max_freq can only keep the window valid, and the answer is only ever
    recorded for windows that were genuinely achievable, so the result
    stays correct while the window never shrinks below the best length.

Complexity:
    Time:  O(n) - each index enters and leaves the window once.
    Space: O(1) - frequency counts for 26 uppercase letters.
"""


def character_replacement(s: str, k: int) -> int:
    """Return the longest substring length makeable of one letter with <= k replacements."""
    counts = [0] * 26
    left = 0
    max_freq = 0
    best = 0

    for right, ch in enumerate(s):
        idx = ord(ch) - ord("A")
        counts[idx] += 1
        max_freq = max(max_freq, counts[idx])

        # Window needs more than k replacements -> slide left edge in.
        while (right - left + 1) - max_freq > k:
            counts[ord(s[left]) - ord("A")] -= 1
            left += 1

        best = max(best, right - left + 1)

    return best


if __name__ == "__main__":
    # Self-checks
    assert character_replacement("ABAB", 2) == 4        # replace both A's (or B's)
    assert character_replacement("AABABBA", 1) == 4     # "AABA" -> "AAAA" style window
    assert character_replacement("AAAA", 0) == 4        # already uniform
    assert character_replacement("ABCDE", 0) == 1       # no replacements allowed
    assert character_replacement("ABBB", 1) == 4        # replace the single A
    assert character_replacement("", 2) == 0            # empty string edge case
    print("All self-checks passed.")
