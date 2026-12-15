class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        c=0
        for i in nums:
            s=0
            while i >0:
                r=i%10
                s+=1
                i=i//10
            if s%2==0:
                c+=1
        return c