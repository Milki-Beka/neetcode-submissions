class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        nums.sort()
        current_len = 1
        max_len = 1

        for i in range(len(nums) - 1):
            if nums[i] == nums[i + 1]:
                continue
            if nums[i + 1] == nums[i] + 1:
                current_len += 1
                max_len = max(max_len, current_len)
            else:
                current_len = 1

        return max_len
