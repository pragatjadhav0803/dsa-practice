"""
Number of Recent Calls (LeetCode 933)

Problem:
    Implement RecentCounter: ping(t) records a request at time t
    (milliseconds, strictly increasing across calls) and returns how many
    requests happened in the inclusive range [t - 3000, t].

Approach (queue as a sliding time window):
    Keep every ping time that is still inside the window in a queue
    (collections.deque). On ping(t), append t, then drop from the front
    while the oldest time is < t - 3000. Because times arrive in
    increasing order, expired pings are always at the front, so each ping
    is added once and removed once. The queue length is the answer.

Complexity:
    Time:  O(1) amortised per ping.
    Space: O(w) where w = number of pings inside any 3000 ms window.
"""

from collections import deque


class RecentCounter:
    """Counts pings in the last 3000 ms (inclusive) using a FIFO queue."""

    def __init__(self) -> None:
        self._window: deque[int] = deque()

    def ping(self, t: int) -> int:
        """Record a ping at time t; return pings within [t - 3000, t]."""
        self._window.append(t)
        cutoff = t - 3000
        while self._window[0] < cutoff:
            self._window.popleft()
        return len(self._window)


if __name__ == "__main__":
    # Self-checks (LeetCode example)
    counter = RecentCounter()
    assert counter.ping(1) == 1        # window [-2999, 1]    -> {1}
    assert counter.ping(100) == 2      # window [-2900, 100]  -> {1, 100}
    assert counter.ping(3001) == 3     # window [1, 3001]     -> {1, 100, 3001}
    assert counter.ping(3002) == 3     # window [2, 3002]     -> 1 expires
    assert counter.ping(7000) == 1     # window [4000, 7000]  -> only 7000 left
    print("All self-checks passed.")
