from typing import List

class Solution:
    def gameOfLife(self, board: List[List[int]]) -> None:
        m, n = len(board), len(board[0])
        
        def count_neighbors(r, c):
            directions = [(-1,-1), (-1,0), (-1,1),
                          (0,-1),         (0,1),
                          (1,-1),  (1,0), (1,1)]
            count = 0
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and board[nr][nc] in (1,2):
                    count += 1
            return count
        
        # Step 1: Apply rules with temporary states
        for i in range(m):
            for j in range(n):
                neighbors = count_neighbors(i, j)
                if board[i][j] == 1:  # live cell
                    if neighbors < 2 or neighbors > 3:
                        board[i][j] = 2  # live → dead
                else:  # dead cell
                    if neighbors == 3:
                        board[i][j] = 3  # dead → live
        
        # Step 2: Finalize states
        for i in range(m):
            for j in range(n):
                if board[i][j] == 2:
                    board[i][j] = 0
                elif board[i][j] == 3:
                    board[i][j] = 1
