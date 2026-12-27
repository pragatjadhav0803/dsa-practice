"""
Longest Substring Without Repeating Characters (LeetCode 3)

Problem:
    Given a string s, find the length of the longest substring
    without repeating characters.

Approach - sliding window with a hash map:
    Keep a window [left, right] that always contains distinct
    characters. Move `right` one step at a time and remember the
    last index where each character was seen.

    If the current character was already seen inside the current
    window, jump `left` to just after that previous occurrence.
    That shrinks the window in one step instead of moving `left`
    one character at a time, so every character is processed once.

    After adjusting, the window is valid again, so update the
    best length seen so far.

    Example: s = "abcabcbb"
        "abc" is valid (length 3). The second "a" forces left past
        the first "a", giving "bca" (still length 3). No window
        ever gets longer, so the answer is 3.

Complexity:
    Time:  O(n) - right moves across the string once, left only
           ever moves forward.
    Space: O(min(n, alphabet size)) for the last-seen map.
"""


def length_of_longest_substring(s: str) -> int:
    last_seen: dict[str, int] = {}
    left = 0
    best = 0

    for right, char in enumerate(s):
        # If char repeats inside the current window, move left
        # past its previous occurrence. The max() guard matters:
        # an old occurrence before `left` is no longer in the
        # window, so it should not pull left backwards.
        if char in last_seen and last_seen[char] >= left:
            left = last_seen[char] + 1

        last_seen[char] = right
        best = max(best, right - left + 1)

    return best


if __name__ == "__main__":
    # Self-checks
    assert length_of_longest_substring("abcabcbb") == 3  # "abc"
    assert length_of_longest_substring("bbbbb") == 1     # "b"
    assert length_of_longest_substring("pwwkew") == 3    # "wke"
    assert length_of_longest_substring("") == 0
    assert length_of_longest_substring(" ") == 1
    assert length_of_longest_substring("dvdf") == 3      # "vdf"
    assert length_of_longest_substring("abba") == 2      # "ab" / "ba"
    print("All tests passed.")
