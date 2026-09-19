import re

class Solution:
    def isPalindrome(self, s: str) -> bool:
        # Step 1: Keep only alphanumeric characters
        filtered = re.sub(r'[^a-zA-Z0-9]', '', s)
        
        # Step 2: Convert to lowercase
        filtered = filtered.lower()
        
        # Step 3: Compare with reverse
        return filtered == filtered[::-1]
