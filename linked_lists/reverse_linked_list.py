"""
Reverse Linked List (LeetCode 206)

Problem:
    Given the head of a singly linked list, reverse the list and
    return the new head.

    Example:
        1 -> 2 -> 3 -> 4 -> 5 -> None
        becomes
        5 -> 4 -> 3 -> 2 -> 1 -> None

Approach (iterative, three pointers):
    Walk through the list once, flipping each node's `next` pointer
    to point at the previous node instead of the following one.
    Three references are enough:
        - `prev`: the head of the already-reversed part (starts None)
        - `curr`: the node being processed
        - `nxt`:  saved next node, so we don't lose the rest of the
                  list when we overwrite `curr.next`
    At the end, `prev` is the new head.

    The key insight: save `curr.next` BEFORE rewiring it, otherwise
    the remainder of the list becomes unreachable.

Complexity:
    Time:  O(n)  -- each node is visited exactly once
    Space: O(1)  -- only three pointers, no extra data structure
"""


class ListNode:
    """A node in a singly linked list."""

    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def reverse_list(head: ListNode | None) -> ListNode | None:
    prev = None
    curr = head

    while curr is not None:
        nxt = curr.next      # 1. save the rest of the list
        curr.next = prev     # 2. flip this node's pointer backwards
        prev = curr          # 3. reversed part grows by one node
        curr = nxt           # 4. move on to the saved next node

    return prev  # prev now points at the old tail = new head


# --- helpers for the self-checks -------------------------------------------

def build(values: list[int]) -> ListNode | None:
    """Build a linked list from a Python list (for testing)."""
    head = None
    for value in reversed(values):
        head = ListNode(value, head)
    return head


def to_list(head: ListNode | None) -> list[int]:
    """Flatten a linked list back to a Python list (for testing)."""
    result = []
    while head is not None:
        result.append(head.val)
        head = head.next
    return result


if __name__ == "__main__":
    # Normal case
    assert to_list(reverse_list(build([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    # Two nodes
    assert to_list(reverse_list(build([1, 2]))) == [2, 1]
    # Single node stays the same
    assert to_list(reverse_list(build([7]))) == [7]
    # Empty list stays empty
    assert to_list(reverse_list(build([]))) == []
    # Reversing twice gives back the original order
    assert to_list(reverse_list(reverse_list(build([1, 2, 3])))) == [1, 2, 3]

    print("All self-checks passed.")
