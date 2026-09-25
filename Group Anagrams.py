from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        anagram_map = defaultdict(list)
        
        for word in strs:
            # Key: sorted characters
            key = tuple(sorted(word))
            anagram_map[key].append(word)
        
        return list(anagram_map.values())
