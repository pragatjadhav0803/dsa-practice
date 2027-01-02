"""
Merge Two Sorted Lists (LeetCode 21)

Problem:
    You are given the heads of two sorted linked lists, list1 and list2.
    Merge the two lists into one sorted list by splicing together the
    nodes of the first two lists. Return the head of the merged list.

Approach:
    Walk both lists at the same time, always attaching the smaller
    current node to the end of the merged list. A dummy head node makes
    the first attachment identical to every later one, so there is no
    special case for "the result is still empty". When one list runs
    out, the rest of the other list is already sorted and every value
    in it is >= everything attached so far, so it can be attached whole.

    No new value nodes are created -- the original nodes are re-linked,
    which is why this uses constant extra space.

Complexity:
    Time:  O(n + m) -- each node is visited once.
    Space: O(1)     -- only a dummy node and a tail pointer.
"""


class ListNode:
    """Singly linked list node."""

    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def merge_two_lists(list1, list2):
    """Merge two sorted linked lists into one sorted list."""
    dummy = ListNode()  # placeholder so the head needs no special case
    tail = dummy

    while list1 is not None and list2 is not None:
        if list1.val <= list2.val:
            tail.next = list1
            list1 = list1.next
        else:
            tail.next = list2
            list2 = list2.next
        tail = tail.next

    # At most one list still has nodes; attach the remainder as-is.
    tail.next = list1 if list1 is not None else list2
    return dummy.next


def build(values):
    """Build a linked list from a Python list (test helper)."""
    dummy = ListNode()
    tail = dummy
    for value in values:
        tail.next = ListNode(value)
        tail = tail.next
    return dummy.next


def to_list(head):
    """Flatten a linked list back to a Python list (test helper)."""
    values = []
    while head is not None:
        values.append(head.val)
        head = head.next
    return values


if __name__ == "__main__":
    # Classic example: interleaving values from both lists.
    assert to_list(merge_two_lists(build([1, 2, 4]), build([1, 3, 4]))) == [1, 1, 2, 3, 4, 4]
    # Both empty.
    assert to_list(merge_two_lists(build([]), build([]))) == []
    # One empty list: the other comes back unchanged.
    assert to_list(merge_two_lists(build([]), build([0]))) == [0]
    assert to_list(merge_two_lists(build([5]), build([]))) == [5]
    # All values of one list smaller than all of the other.
    assert to_list(merge_two_lists(build([1, 2, 3]), build([10, 20]))) == [1, 2, 3, 10, 20]
    # Negative values and duplicates.
    assert to_list(merge_two_lists(build([-5, -1, 0]), build([-3, 0, 0, 7]))) == [-5, -3, -1, 0, 0, 0, 7]
    print("All self-checks passed.")
