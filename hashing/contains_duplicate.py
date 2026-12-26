"""Contains Duplicate (LeetCode 217) - Hashing

Problem:
    Given an integer array nums, return True if any value appears at
    least twice in the array, and return False if every element is
    distinct.

Approach:
    Walk through the array once and keep every value we have already
    seen in a hash set.
    - If the current value is already in the set, we have found a
      duplicate, so return True immediately.
    - Otherwise add it to the set and continue.
    If we finish the whole array without a repeat, return False.

    Why a set? Checking "have I seen this before?" in a set is O(1)
    on average, so one pass is enough. The brute-force check of every
    pair would take O(n^2) time.

Complexity:
    Time:  O(n) - one pass over the array, each set lookup/insert is
           O(1) on average.
    Space: O(n) - in the worst case (all distinct) the set stores
           every element.
"""


def contains_duplicate(nums: list[int]) -> bool:
    seen: set[int] = set()

    for num in nums:
        if num in seen:
            return True
        seen.add(num)

    return False


if __name__ == "__main__":
    # Self-checks
    assert contains_duplicate([1, 2, 3, 1]) is True
    assert contains_duplicate([1, 2, 3, 4]) is False
    assert contains_duplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]) is True
    assert contains_duplicate([]) is False
    assert contains_duplicate([7]) is False
    assert contains_duplicate([-1, -2, -1]) is True

    print("All self-checks passed.")
