class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        even=0
        for i in nums:
            digits=0
            if i==0:
                digits=1
            while i>0:
                i=i//10
                digits+=1
            if  digits % 2==0:
                even+=1
        return even
