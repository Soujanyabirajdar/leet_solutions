from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t:
            return ""
        
        # Frequency of characters in t
        target_count = Counter(t)
        required = len(target_count)
        
        left = 0
        formed = 0
        window_count = {}
        
        min_len = float("inf")
        min_window = (0, 0)
        
        for right, char in enumerate(s):
            window_count[char] = window_count.get(char, 0) + 1
            
            # Check if current char satisfies target requirement
            if char in target_count and window_count[char] == target_count[char]:
                formed += 1
            
            # Try to shrink window from left
            while left <= right and formed == required:
                if right - left + 1 < min_len:
                    min_len = right - left + 1
                    min_window = (left, right)
                
                # Remove leftmost char
                left_char = s[left]
                window_count[left_char] -= 1
                if left_char in target_count and window_count[left_char] < target_count[left_char]:
                    formed -= 1
                left += 1
        
        return "" if min_len == float("inf") else s[min_window[0]:min_window[1]+1]


# Example runs
sol = Solution()
print(sol.minWindow("ADOBECODEBANC", "ABC"))  # Output: "BANC"
print(sol.minWindow("a", "a"))                # Output: "a"
print(sol.minWindow("a", "aa"))               # Output: ""
