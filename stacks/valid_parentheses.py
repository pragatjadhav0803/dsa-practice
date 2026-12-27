"""
Valid Parentheses (LeetCode 20)

Given a string `s` containing just the characters '(', ')', '{', '}', '[' and ']',
determine if the input string is valid.

An input string is valid if:
1. Open brackets are closed by the same type of brackets.
2. Open brackets are closed in the correct order.
3. Every close bracket has a corresponding open bracket of the same type.

Approach - Stack:
A stack is the natural fit because the most recently opened bracket must be
the first one to close (last-in, first-out). Scan the string left to right:
- If the character is an opening bracket, push it onto the stack.
- If it is a closing bracket, the top of the stack must be its matching
  opening bracket; if the stack is empty or the top does not match, the
  string is invalid. Otherwise pop the matching opening bracket.
At the end, the string is valid only if the stack is empty, meaning every
opening bracket was matched and closed.

Complexity:
- Time: O(n), where n is the length of the string (each character is
  pushed and popped at most once).
- Space: O(n) in the worst case, e.g. a string of only opening brackets.
"""


def is_valid(s: str) -> bool:
    """Return True if the bracket string `s` is valid, otherwise False."""
    # Map each closing bracket to the opening bracket it must match.
    matching_open = {")": "(", "]": "[", "}": "{"}
    stack: list[str] = []

    for char in s:
        if char in matching_open:
            # Closing bracket: it must match the most recent opening bracket.
            if not stack or stack.pop() != matching_open[char]:
                return False
        else:
            # Opening bracket: remember it so we can match it later.
            stack.append(char)

    # Valid only if no opening brackets are left unmatched.
    return not stack


if __name__ == "__main__":
    # Self-checks covering valid pairs, nesting, wrong order, and leftovers.
    assert is_valid("()") is True
    assert is_valid("()[]{}") is True
    assert is_valid("{[()]}") is True
    assert is_valid("") is True
    assert is_valid("(]") is False
    assert is_valid("([)]") is False
    assert is_valid("(") is False
    assert is_valid(")") is False
    assert is_valid("(((") is False
    print("All self-checks passed.")
