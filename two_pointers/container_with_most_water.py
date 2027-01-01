"""Container With Most Water (LeetCode 11)

Given heights of vertical lines, choose two lines that together with the
x-axis form a container holding the most water.

Approach - two pointers:
    Start with the widest container (leftmost and rightmost lines).
    The area is limited by the shorter line: area = min(h[l], h[r]) * (r - l).
    Moving the taller line inward can only shrink the width while the
    height stays capped by the shorter line, so it can never help.
    Therefore always move the shorter line inward, hoping to find a
    taller one. Every candidate that could beat the current best is
    still considered, so the single pass finds the optimum.

Complexity:
    Time:  O(n)  - each pointer moves at most n steps in total.
    Space: O(1)  - only a few variables are kept.
"""


def max_area(height: list[int]) -> int:
    """Return the maximum water area between any two lines."""
    left, right = 0, len(height) - 1
    best = 0

    while left < right:
        width = right - left
        limiting_height = min(height[left], height[right])
        best = max(best, limiting_height * width)

        # Discard the shorter line: keeping it caps the height while
        # the width only shrinks, so no better container uses it.
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1

    return best


if __name__ == "__main__":
    # Self-checks (examples from the problem statement plus edge cases).
    assert max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert max_area([1, 1]) == 1
    assert max_area([4, 3, 2, 1, 4]) == 16
    assert max_area([1, 2, 1]) == 2
    assert max_area([2, 3, 4, 5, 18, 17, 6]) == 17
    print("All self-checks passed.")
