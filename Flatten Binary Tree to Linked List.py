class Solution:
    def flatten(self, root: Optional[TreeNode]) -> None:
        cur = root
        while cur:
            if cur.left:
                # find the tail of the left subtree
                tail = cur.left
                while tail.right:
                    tail = tail.right
                # splice the right subtree after the tail
                tail.right = cur.right
                # move left subtree to the right
                cur.right = cur.left
                cur.left = None
            cur = cur.right