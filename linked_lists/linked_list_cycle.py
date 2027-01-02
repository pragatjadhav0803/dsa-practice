"""
Linked List Cycle (LeetCode 141)

Problem:
    Given the head of a linked list, determine whether the list has a
    cycle in it -- i.e. some node's next pointer points back to an
    earlier node, so following next pointers never reaches None.

Approach:
    Floyd's tortoise and hare. Two pointers move through the list at
    different speeds: slow advances one node per step, fast advances
    two. If there is no cycle, fast reaches the end (None) and we
    return False. If there is a cycle, fast eventually laps slow
    inside the loop -- the gap between them shrinks by one node per
    step once both are in the cycle, so they must meet.

    A hash set of visited nodes also works, but it costs O(n) extra
    space; the two-pointer version needs none.

Complexity:
    Time:  O(n) -- fast traverses at most twice the list length.
    Space: O(1) -- two pointers only.
"""


class ListNode:
    """Singly linked list node."""

    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def has_cycle(head):
    """Return True if the linked list contains a cycle."""
    slow = head
    fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next          # one step
        fast = fast.next.next     # two steps
        if slow is fast:          # fast lapped slow -> cycle
            return True
    return False


def build(values, cycle_pos=-1):
    """Build a list; if cycle_pos >= 0, tail links back to that index."""
    nodes = [ListNode(value) for value in values]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    if nodes and cycle_pos >= 0:
        nodes[-1].next = nodes[cycle_pos]
    return nodes[0] if nodes else None


if __name__ == "__main__":
    # Cycle back to the second node (classic example).
    assert has_cycle(build([3, 2, 0, -4], cycle_pos=1)) is True
    # Cycle back to the head.
    assert has_cycle(build([1, 2], cycle_pos=0)) is True
    # Single node pointing to itself.
    assert has_cycle(build([1], cycle_pos=0)) is True
    # No cycle: plain list, single node, and empty list.
    assert has_cycle(build([1, 2, 3, 4])) is False
    assert has_cycle(build([1])) is False
    assert has_cycle(build([])) is False
    # Duplicate values are not a cycle -- identity matters, not value.
    assert has_cycle(build([1, 1, 1])) is False
    print("All self-checks passed.")
