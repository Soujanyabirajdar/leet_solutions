# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        best = float('-inf')

        def gain(node):
            nonlocal best
            if not node:
                return 0
            left = max(gain(node.left), 0)
            right = max(gain(node.right), 0)

            # Best path that uses this node as the "top" (can bend here)
            best = max(best, node.val + left + right)

            # Best path the parent can extend: only one side
            return node.val + max(left, right)

        gain(root)
        return best