"""
Two Sum (LeetCode 1) — Arrays / Hashing

Problem:
    Given a list of integers `nums` and an integer `target`, return the
    indices of the two numbers that add up to `target`. Exactly one
    solution exists, and the same element cannot be used twice.

Approach (hash map, one pass):
    The brute-force way checks every pair — O(n^2). Instead, walk through
    the list once and remember every value we have already seen along
    with its index. For the current number x, the partner we need is
    (target - x). If that partner is already in the map, we have found
    the pair. If not, store x and move on.

    Key idea: trading space for time. A hash map gives O(1) average
    lookups, so we never need to re-scan the list for the partner.

Complexity:
    Time:  O(n)  — single pass, O(1) average map operations.
    Space: O(n)  — in the worst case we store every element.
"""


def two_sum(nums: list[int], target: int) -> list[int]:
    seen: dict[int, int] = {}  # value -> index where we saw it

    for index, value in enumerate(nums):
        complement = target - value
        if complement in seen:
            return [seen[complement], index]
        seen[value] = index

    return []  # Problem guarantees a solution, so this is unreachable.


if __name__ == "__main__":
    # Quick self-checks
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]  # same value, different indices
    assert two_sum([-1, -2, -3, -4, -5], -8) == [2, 4]
    print("All tests passed.")
