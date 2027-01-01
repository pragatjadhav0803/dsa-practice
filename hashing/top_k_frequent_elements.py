"""
Top K Frequent Elements (LeetCode 347)

Given an integer array `nums` and an integer `k`, return the `k` most
frequent elements. The answer may be in any order.

Approach — hash map + bucket sort
----------------------------------
1. Count how often each value appears with a hash map.
2. Make buckets indexed by frequency: bucket[f] holds every value that
   appears exactly f times. A value can appear at most len(nums) times,
   so we need len(nums) + 1 buckets.
3. Walk the buckets from the highest frequency down, collecting values
   until we have k of them.

Why not just sort by frequency? Sorting costs O(m log m) where m is the
number of distinct values. Bucket sort avoids the comparison sort
because frequencies are bounded by n, giving linear time.

Complexity
----------
Time:  O(n) — counting is O(n), and scanning all buckets is O(n).
Space: O(n) — the counts map and the buckets together hold O(n) entries.
"""


def top_k_frequent(nums: list[int], k: int) -> list[int]:
    # Step 1: count occurrences of each value.
    counts: dict[int, int] = {}
    for num in nums:
        counts[num] = counts.get(num, 0) + 1

    # Step 2: bucket values by their frequency.
    buckets: list[list[int]] = [[] for _ in range(len(nums) + 1)]
    for value, freq in counts.items():
        buckets[freq].append(value)

    # Step 3: collect from the highest frequency downwards.
    result: list[int] = []
    for freq in range(len(buckets) - 1, 0, -1):
        for value in buckets[freq]:
            result.append(value)
            if len(result) == k:
                return result
    return result


if __name__ == "__main__":
    # Self-checks (order does not matter, so compare as sets).
    assert set(top_k_frequent([1, 1, 1, 2, 2, 3], 2)) == {1, 2}
    assert top_k_frequent([1], 1) == [1]
    assert set(top_k_frequent([4, 4, 4, 4, 5, 5, 6], 2)) == {4, 5}
    assert set(top_k_frequent([-1, -1, 2, 2, 2], 1)) == {2}
    assert set(top_k_frequent([1, 2, 3], 3)) == {1, 2, 3}
    print("All self-checks passed.")
