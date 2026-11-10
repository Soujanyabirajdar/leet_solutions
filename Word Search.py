class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        m, n = len(board), len(board[0])

        def dfs(i, j, index):
            # All characters matched
            if index == len(word):
                return True

            # Check boundaries and character match
            if (i < 0 or i >= m or j < 0 or j >= n or
                board[i][j] != word[index]):
                return False

            # Mark cell as visited
            temp = board[i][j]
            board[i][j] = '#'

            # Explore four directions
            found = (
                dfs(i + 1, j, index + 1) or
                dfs(i - 1, j, index + 1) or
                dfs(i, j + 1, index + 1) or
                dfs(i, j - 1, index + 1)
            )

            # Restore original character
            board[i][j] = temp

            return found

        # Try starting from every cell
        for i in range(m):
            for j in range(n):
                if dfs(i, j, 0):
                    return True

        return False