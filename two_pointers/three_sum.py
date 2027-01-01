"""3Sum (LeetCode 15)

Given an integer array, return all unique triplets [a, b, c] such that
a + b + c == 0, with no duplicate triplets in the answer.

Approach - sort + two pointers:
    Sorting lets us fix one value at a time and search the remaining
    suffix for a pair summing to its negative with two pointers:
    if the pair sum is too small, move the left pointer up; if too
    large, move the right pointer down. Skipping equal neighbours
    after fixing a value and after recording a triplet keeps every
    triplet unique without needing a set of tuples. The outer loop
    can stop once the fixed value is positive, because the sorted
    suffix then contains only positive values too.

Complexity:
    Time:  O(n^2) - sorting is O(n log n); for each of n fixed values
                    the two pointers scan the suffix once.
    Space: O(1) extra besides the output (ignoring sort internals).
"""


def three_sum(nums: list[int]) -> list[list[int]]:
    """Return all unique triplets in nums that sum to zero."""
    nums = sorted(nums)
    triplets: list[list[int]] = []

    for i, fixed in enumerate(nums):
        if fixed > 0:
            break  # sorted: no later triplet can sum back to zero
        if i > 0 and fixed == nums[i - 1]:
            continue  # same fixed value would repeat earlier triplets

        left, right = i + 1, len(nums) - 1
        while left < right:
            total = fixed + nums[left] + nums[right]
            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                triplets.append([fixed, nums[left], nums[right]])
                left += 1
                right -= 1
                # Skip duplicates so the same triplet is not repeated.
                while left < right and nums[left] == nums[left - 1]:
                    left += 1
                while left < right and nums[right] == nums[right + 1]:
                    right -= 1

    return triplets


if __name__ == "__main__":
    # Self-checks (examples from the problem statement plus edge cases).
    assert three_sum([-1, 0, 1, 2, -1, -4]) == [[-1, -1, 2], [-1, 0, 1]]
    assert three_sum([0, 1, 1]) == []
    assert three_sum([0, 0, 0]) == [[0, 0, 0]]
    assert three_sum([-2, 0, 1, 1, 2]) == [[-2, 0, 2], [-2, 1, 1]]
    assert three_sum([]) == []
    print("All self-checks passed.")
