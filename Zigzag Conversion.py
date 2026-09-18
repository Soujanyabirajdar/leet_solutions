class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1 or numRows >= len(s):
            return s
        
        rows = [""] * numRows
        curRow, goingDown = 0, False
        
        for c in s:
            rows[curRow] += c
            # Flip direction at top or bottom
            if curRow == 0 or curRow == numRows - 1:
                goingDown = not goingDown
            # Move pointer
            curRow += 1 if goingDown else -1
        
        return "".join(rows)
