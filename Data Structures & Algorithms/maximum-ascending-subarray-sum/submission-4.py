class Solution:
    def maxAscendingSum(self, nums: List[int]) -> int:
        x = nums[0]
        y = 0
        for i in range(len(nums) - 1):
            if nums[i] < nums[i + 1]:
                x += nums[i + 1]
            else:
                if x > y:
                    y = x
                x = nums[i + 1]  
        return max(x,y)
