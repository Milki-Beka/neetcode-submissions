class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        nums.sort()
        curr=nums[0]
        if curr!=0:
            return 0
        for i in nums[1::]:
            if i==curr+1:
                curr+=1  
        return curr+1