from collections import deque
from typing import List

class Solution:
    def snakesAndLadders(self, board: List[List[int]]) -> int:
        n = len(board)
        target = n * n

        def get_position(square):
            r = (square - 1) // n
            c = (square - 1) % n

            row = n - 1 - r

            if r % 2 == 1:
                col = n - 1 - c
            else:
                col = c

            return row, col

        queue = deque([(1, 0)])
        visited = {1}

        while queue:
            square, moves = queue.popleft()

            if square == target:
                return moves

            for next_square in range(square + 1, min(square + 6, target) + 1):
                r, c = get_position(next_square)

                if board[r][c] != -1:
                    destination = board[r][c]
                else:
                    destination = next_square

                if destination not in visited:
                    visited.add(destination)
                    queue.append((destination, moves + 1))

        return -1