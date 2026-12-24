"""
Best Time to Buy and Sell Stock (LeetCode 121)
-----------------------------------------------
Given an array `prices` where prices[i] is the price of a stock on day i,
find the maximum profit from one transaction: buy on one day and sell on
a later day. If no profit is possible, return 0.

Example:
    prices = [7, 1, 5, 3, 6, 4]  ->  5   (buy at 1, sell at 6)
    prices = [7, 6, 4, 3, 1]     ->  0   (price only falls)

Approach (single pass):
    A brute-force check of every buy/sell pair is O(n^2). Instead, walk the
    array once while remembering the cheapest price seen so far. On each
    day, the best profit from selling today is `price - min_price_so_far`,
    so keep the maximum of that value as we go.

    This works because for any sell day, the best possible buy day before
    it is simply the day with the minimum price up to that point -- we do
    not need to revisit earlier pairs.

Complexity:
    Time:  O(n)  -- one pass over the prices.
    Space: O(1)  -- only two variables are stored.
"""


def max_profit(prices: list[int]) -> int:
    """Return the maximum profit from at most one buy-sell transaction."""
    min_price = float("inf")  # cheapest price seen so far
    best_profit = 0           # best profit found so far (never negative)

    for price in prices:
        # A cheaper price today is a better future buying opportunity.
        if price < min_price:
            min_price = price
        # Otherwise, check whether selling today beats our best profit.
        elif price - min_price > best_profit:
            best_profit = price - min_price

    return best_profit


if __name__ == "__main__":
    # Self-checks covering the classic cases and edge cases.
    assert max_profit([7, 1, 5, 3, 6, 4]) == 5
    assert max_profit([7, 6, 4, 3, 1]) == 0   # only falling prices
    assert max_profit([1, 2]) == 1
    assert max_profit([2, 4, 1]) == 2
    assert max_profit([5]) == 0              # single day, no transaction
    assert max_profit([]) == 0               # empty input
    print("All checks passed.")
