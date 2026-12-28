"""
Implement Queue using Stacks (LeetCode 232)

Problem:
    Implement a first-in-first-out (FIFO) queue using only two stacks.
    The queue should support push(x), pop(), peek(), and empty().

Approach:
    A stack is last-in-first-out (LIFO), the opposite order of a queue.
    Using two stacks fixes this: reversing a reversed order restores
    the original order.

    - `in_stack`  : new elements are pushed here.
    - `out_stack` : elements are popped/peeked from here.

    When `out_stack` is empty and we need to pop or peek, we move every
    element from `in_stack` to `out_stack`. This reversal puts the
    oldest element on top of `out_stack`, ready to leave first.
    We only refill when `out_stack` is empty, so each element moves
    between the stacks at most once.

Example:
    queue.push(1); queue.push(2)
    queue.peek()  -> 1   (oldest element, even though 2 was pushed last)
    queue.pop()   -> 1
    queue.empty() -> False

Complexity:
    - push:  O(1) time
    - pop:   amortised O(1) time (occasionally O(n) when refilling,
             but each element is moved only once overall)
    - peek:  amortised O(1) time
    - empty: O(1) time
    - Space: O(n), where n is the number of elements in the queue
"""


class MyQueue:
    """A FIFO queue built from two LIFO stacks."""

    def __init__(self) -> None:
        self.in_stack: list[int] = []   # receives new elements
        self.out_stack: list[int] = []  # serves elements in FIFO order

    def push(self, x: int) -> None:
        """Add x to the back of the queue."""
        self.in_stack.append(x)

    def _refill_out_stack(self) -> None:
        """Move all elements to out_stack, reversing their order.

        Only called when out_stack is empty, so the oldest element
        ends up on top.
        """
        while self.in_stack:
            self.out_stack.append(self.in_stack.pop())

    def pop(self) -> int:
        """Remove and return the element at the front of the queue."""
        if not self.out_stack:
            self._refill_out_stack()
        return self.out_stack.pop()

    def peek(self) -> int:
        """Return the element at the front without removing it."""
        if not self.out_stack:
            self._refill_out_stack()
        return self.out_stack[-1]

    def empty(self) -> bool:
        """Return True if the queue holds no elements."""
        return not self.in_stack and not self.out_stack


if __name__ == "__main__":
    # Self-checks
    q = MyQueue()
    assert q.empty() is True

    q.push(1)
    q.push(2)
    assert q.peek() == 1          # 1 entered first, so it is at the front
    assert q.pop() == 1
    assert q.empty() is False
    assert q.pop() == 2
    assert q.empty() is True

    # Interleaved pushes and pops: refill must not disturb the order
    q.push(1)
    q.push(2)
    assert q.pop() == 1
    q.push(3)                     # goes to in_stack while 2 is in out_stack
    assert q.peek() == 2          # 2 is still ahead of 3
    assert q.pop() == 2
    assert q.pop() == 3
    assert q.empty() is True

    print("All self-checks passed.")
