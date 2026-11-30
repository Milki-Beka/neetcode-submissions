class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        x = []
        num=set(nums)
        for i in range(1, len(nums) + 1):
            if i not in num:
                x.append(i)

        return x