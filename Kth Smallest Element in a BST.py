class Solution:
    def kthSmallest(self, root, k):
        self.values = []

        def inorder(node):
            if not node:
                return

            inorder(node.left)
            self.values.append(node.val)
            inorder(node.right)

        inorder(root)

        return self.values[k - 1]