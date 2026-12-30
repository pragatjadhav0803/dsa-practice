"""
Maximum Subarray (Kadane's Algorithm)

Problem:
    Given an integer array `nums`, find the contiguous subarray
    (containing at least one number) with the largest sum and
    return that sum.

    Example:
        nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
        Answer: 6, from the subarray [4, -1, 2, 1].

Approach (Kadane's algorithm):
    Walk through the array once, keeping two values:

    - `current_sum`: the best sum of a subarray that ends at the
      current position. At each number we either extend the
      previous subarray by adding the number, or start a fresh
      subarray at this number -- whichever gives the larger sum.
      Starting fresh is better exactly when `current_sum` has
      become negative, because a negative prefix can only drag
      down anything that follows it.
    - `best_sum`: the largest `current_sum` seen so far, i.e. the
      answer for the whole array processed up to now.

    Both values start at `nums[0]` (not 0), so an all-negative
    array correctly returns its single largest element instead
    of an empty subarray's 0.

Complexity:
    Time:  O(n) -- one pass over the array.
    Space: O(1) -- only two running values are kept.
"""


def max_subarray(nums: list[int]) -> int:
    """Return the largest sum of any contiguous subarray of `nums`."""
    if not nums:
        raise ValueError("nums must contain at least one number")

    current_sum = nums[0]  # Best subarray sum ending at this index.
    best_sum = nums[0]  # Best subarray sum seen anywhere so far.

    for num in nums[1:]:
        # Extend the previous subarray, or restart at `num`.
        current_sum = max(num, current_sum + num)
        best_sum = max(best_sum, current_sum)

    return best_sum


if __name__ == "__main__":
    # Self-checks covering the classic example, all-negative input,
    # a single element, and all-positive input.
    assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert max_subarray([-3, -1, -2]) == -1
    assert max_subarray([5]) == 5
    assert max_subarray([1, 2, 3, 4]) == 10
    assert max_subarray([5, 4, -1, 7, 8]) == 23
    print("All self-checks passed.")
