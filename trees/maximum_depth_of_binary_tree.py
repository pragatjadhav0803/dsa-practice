"""
Maximum Depth of Binary Tree (LeetCode 104)

Problem:
    Given the root of a binary tree, return its maximum depth.
    The maximum depth is the number of nodes along the longest path
    from the root down to the farthest leaf node.

Approach (recursive DFS):
    The depth of a tree is 1 + the deeper of its two subtrees.
    An empty tree (None) has depth 0, which is the base case that
    stops the recursion at the leaves' children.
    Each node is visited exactly once, and the answer bubbles up
    from the leaves to the root.

Example:
    Tree:      3
              / \
             9   20
                /  \
               15   7
    Longest root-to-leaf path: 3 -> 20 -> 15 (or 7), so depth = 3.

Complexity:
    Time:  O(n) - every node is visited once.
    Space: O(h) - recursion stack, where h is the tree height
           (O(log n) for a balanced tree, O(n) in the worst case
           of a skewed tree).
"""


class TreeNode:
    """A node in a binary tree."""

    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def max_depth(root: TreeNode | None) -> int:
    # Base case: an empty subtree contributes no depth.
    if root is None:
        return 0

    # Depth = this node + the deeper side below it.
    left_depth = max_depth(root.left)
    right_depth = max_depth(root.right)
    return 1 + max(left_depth, right_depth)


if __name__ == "__main__":
    # Empty tree -> depth 0.
    assert max_depth(None) == 0

    # Single node -> depth 1.
    assert max_depth(TreeNode(1)) == 1

    # Example from the problem: depth 3.
    root = TreeNode(
        3,
        left=TreeNode(9),
        right=TreeNode(20, left=TreeNode(15), right=TreeNode(7)),
    )
    assert max_depth(root) == 3

    # Skewed tree (a chain of 4 nodes) -> depth 4.
    chain = TreeNode(1, right=TreeNode(2, right=TreeNode(3, right=TreeNode(4))))
    assert max_depth(chain) == 4

    # Unbalanced tree: left side deeper than right side.
    unbalanced = TreeNode(1, left=TreeNode(2, left=TreeNode(3)), right=TreeNode(4))
    assert max_depth(unbalanced) == 3

    print("All tests passed.")
