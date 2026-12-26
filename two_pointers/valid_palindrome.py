"""
Valid Palindrome (LeetCode 125)

Problem:
    Given a string s, return True if it is a palindrome after converting
    all uppercase letters to lowercase and removing all non-alphanumeric
    characters. Otherwise, return False.

Approach (two pointers):
    Place one pointer at the start and one at the end of the string.
    Move each pointer inward, skipping any character that is not a
    letter or digit. Compare the remaining characters case-insensitively.
    If any pair differs, the string is not a palindrome. If the pointers
    meet or cross without a mismatch, it is a palindrome.

    This avoids building a cleaned copy of the string, so it uses no
    extra space proportional to the input size.

Complexity:
    Time:  O(n) - each character is visited at most once.
    Space: O(1) - only two index pointers are stored.
"""


def is_palindrome(s: str) -> bool:
    """Return True if s is a palindrome, ignoring case and non-alphanumerics."""
    left, right = 0, len(s) - 1

    while left < right:
        # Skip characters that should be ignored.
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1

        # Compare the current pair case-insensitively.
        if s[left].lower() != s[right].lower():
            return False

        left += 1
        right -= 1

    return True


if __name__ == "__main__":
    # Self-checks
    assert is_palindrome("A man, a plan, a canal: Panama") is True
    assert is_palindrome("race a car") is False
    assert is_palindrome(" ") is True
    assert is_palindrome("0P") is False
    assert is_palindrome("Madam") is True
    assert is_palindrome("No 'x' in Nixon") is True
    assert is_palindrome("") is True
    assert is_palindrome("a") is True
    print("All self-checks passed.")
