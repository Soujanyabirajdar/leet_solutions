from typing import List

class Solution:
    def jump(self, nums: List[int]) -> int:
        jumps = 0
        currentEnd = 0
        farthest = 0
        
        # We stop at n-2 because once we reach the last index, no more jumps are needed
        for i in range(len(nums) - 1):
            farthest = max(farthest, i + nums[i])
            
            # If we've reached the end of the current jump range
            if i == currentEnd:
                jumps += 1
                currentEnd = farthest
        
        return jumps