"""
Climbing Stairs (LeetCode 70)
=============================
You are climbing a staircase with n steps. Each time you can climb
either 1 or 2 steps. In how many distinct ways can you climb to the top?

Example:
    n = 2 -> 2   (1+1, 2)
    n = 3 -> 3   (1+1+1, 1+2, 2+1)

Approach (Dynamic Programming, bottom-up with O(1) space):
    To reach step i, your last move came from either step i-1
    (a 1-step climb) or step i-2 (a 2-step climb). So:

        ways(i) = ways(i-1) + ways(i-2)

    This is exactly the Fibonacci recurrence. We only need the last
    two values, so instead of storing the whole DP table we keep
    two variables and roll them forward.

    Base cases: ways(0) = 1 (one way to stand at the bottom),
                ways(1) = 1 (only a single 1-step).

Complexity:
    Time:  O(n)   - one pass over the steps.
    Space: O(1)   - only two variables, no DP array.
"""


def climb_stairs(n: int) -> int:
    """Return the number of distinct ways to climb n steps (1 or 2 at a time)."""
    if n <= 1:
        return 1

    # ways for steps i-2 and i-1, starting from steps 0 and 1.
    prev_two, prev_one = 1, 1
    for _ in range(2, n + 1):
        current = prev_one + prev_two
        prev_two, prev_one = prev_one, current
    return prev_one


if __name__ == "__main__":
    # Self-checks
    assert climb_stairs(1) == 1
    assert climb_stairs(2) == 2
    assert climb_stairs(3) == 3
    assert climb_stairs(4) == 5
    assert climb_stairs(5) == 8
    assert climb_stairs(10) == 89
    print("All self-checks passed.")
