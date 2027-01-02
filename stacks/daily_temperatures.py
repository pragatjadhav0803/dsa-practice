"""
Daily Temperatures (LeetCode 739)

Problem:
    Given a list `temperatures` of daily temperatures, return a list
    `answer` where answer[i] is the number of days you have to wait after
    day i to get a warmer temperature. If there is no future warmer day,
    answer[i] is 0.

Approach (monotonic decreasing stack):
    Scan days left to right, keeping a stack of indices whose temperatures
    are still waiting for a warmer day. The stack stays in decreasing
    temperature order. When today's temperature is warmer than the day on
    top of the stack, today is that day's answer: pop it and record the
    distance. Repeat while the top is cooler, then push today.
    Every index is pushed and popped at most once, so the scan is linear
    even though there is an inner while loop.

Complexity:
    Time:  O(n) - each day enters and leaves the stack once.
    Space: O(n) - worst case (strictly decreasing temperatures) every
           index stays on the stack.
"""


def daily_temperatures(temperatures: list[int]) -> list[int]:
    """Return, for each day, days to wait for a warmer temperature (0 if none)."""
    answer = [0] * len(temperatures)
    stack: list[int] = []  # indices with decreasing temperatures, awaiting a warmer day

    for today, temp in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < temp:
            cooler_day = stack.pop()
            answer[cooler_day] = today - cooler_day
        stack.append(today)

    return answer


if __name__ == "__main__":
    # Self-checks
    assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert daily_temperatures([30, 40, 50, 60]) == [1, 1, 1, 0]   # always warmer next day
    assert daily_temperatures([60, 50, 40, 30]) == [0, 0, 0, 0]   # never warmer
    assert daily_temperatures([70]) == [0]                        # single day
    assert daily_temperatures([]) == []                           # empty input edge case
    print("All self-checks passed.")
