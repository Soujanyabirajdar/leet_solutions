# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:
        if not inorder or not postorder:
            return None
        
        # Map from node value to its index in inorder for quick lookup
        inorder_index_map = {value: idx for idx, value in enumerate(inorder)}
        
        def helper(in_left: int, in_right: int) -> TreeNode | None:
            if in_left > in_right:
                return None
            
            # The current root is the last element in postorder list
            root_val = postorder.pop()
            root = TreeNode(root_val)
            
            # Root splits inorder array into left and right subtrees
            index = inorder_index_map[root_val]
            
            # Build right subtree first then left subtree
            root.right = helper(index + 1, in_right)
            root.left = helper(in_left, index - 1)
            
            return root
        
        # Build the tree from the entire range of inorder
        return helper(0, len(inorder) - 1)
