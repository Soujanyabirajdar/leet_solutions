class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:

        root = TrieNode()

        # Build Trie
        for w in words:
            node = root

            for ch in w:
                if ch not in node.children:
                    node.children[ch] = TrieNode()

                node = node.children[ch]

            node.word = w

        rows = len(board)
        cols = len(board[0])
        result = []

        def dfs(r, c, node):

            ch = board[r][c]

            if ch not in node.children:
                return

            node = node.children[ch]

            if node.word:
                result.append(node.word)
                node.word = None

            board[r][c] = '#'

            for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:

                nr = r + dr
                nc = c + dc

                if 0 <= nr < rows and 0 <= nc < cols:
                    if board[nr][nc] != '#':
                        dfs(nr, nc, node)

            board[r][c] = ch

            if not node.children:
                parent = root
                # No need to prune here for correctness.

        for r in range(rows):
            for c in range(cols):
                dfs(r, c, root)

        return result