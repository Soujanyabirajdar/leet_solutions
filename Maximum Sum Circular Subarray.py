class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        total = sum(nums)

        # Kadane's algorithm for maximum subarray
        max_sum = nums[0]
        curr_max = 0

        # Kadane's algorithm for minimum subarray
        min_sum = nums[0]
        curr_min = 0

        for num in nums:
            curr_max = max(num, curr_max + num)
            max_sum = max(max_sum, curr_max)

            curr_min = min(num, curr_min + num)
            min_sum = min(min_sum, curr_min)

        # Handle the all-negative case
        if max_sum < 0:
            return max_sum

        # Maximum circular subarray
        return max(max_sum, total - min_sum)