"""
# Definition for a QuadTree node.
class Node:
    def __init__(self, val, isLeaf, topLeft, topRight, bottomLeft, bottomRight):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight
"""

class Solution:
    def construct(self, grid):
        
        def dfs(r, c, size):
            
            # Check whether all elements are identical
            same = True
            val = grid[r][c]
            
            for i in range(r, r + size):
                for j in range(c, c + size):
                    if grid[i][j] != val:
                        same = False
                        break
                if not same:
                    break
            
            # If all elements are same, create a leaf node
            if same:
                return Node(val == 1, True, None, None, None, None)
            
            # Divide the grid into four quadrants
            half = size // 2
            
            topLeft = dfs(r, c, half)
            topRight = dfs(r, c + half, half)
            bottomLeft = dfs(r + half, c, half)
            bottomRight = dfs(r + half, c + half, half)
            
            # Create an internal node
            return Node(
                True,
                False,
                topLeft,
                topRight,
                bottomLeft,
                bottomRight
            )
        
        return dfs(0, 0, len(grid))