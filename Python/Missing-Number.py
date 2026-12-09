class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        size=len(nums)
        for i in range(size +1):
            if i not in nums:
                return i
