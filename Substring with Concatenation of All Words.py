from collections import Counter

class Solution:
    def findSubstring(self, s: str, words: list[str]) -> list[int]:
        if not s or not words:
            return []
        
        word_len = len(words[0])
        word_count = len(words)
        substring_len = word_len * word_count
        word_freq = Counter(words)
        
        result = []
        
        # Try every possible starting offset within word length
        for i in range(word_len):
            left = i
            right = i
            current_count = Counter()
            
            while right + word_len <= len(s):
                word = s[right:right+word_len]
                right += word_len
                
                if word in word_freq:
                    current_count[word] += 1
                    
                    # Shrink window if word appears too many times
                    while current_count[word] > word_freq[word]:
                        left_word = s[left:left+word_len]
                        current_count[left_word] -= 1
                        left += word_len
                    
                    # If window matches exactly
                    if right - left == substring_len:
                        result.append(left)
                else:
                    # Reset window if invalid word
                    current_count.clear()
                    left = right
        
        return result


# Example runs
sol = Solution()
print(sol.findSubstring("barfoothefoobarman", ["foo","bar"]))  
# Output: [0, 9]

print(sol.findSubstring("wordgoodgoodgoodbestword", ["word","good","best","word"]))  
# Output: []

print(sol.findSubstring("barfoofoobarthefoobarman", ["bar","foo","the"]))  
# Output: [6, 9, 12]
