class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # nums.sort()
        # for i in nums:
        #     if i != 0:
        #         continue
        #     nums.pop(0)
        #     nums.append(0)

        count = nums.count(0)

        for _ in range(count):
            nums.remove(0)
            nums.append(0)
        