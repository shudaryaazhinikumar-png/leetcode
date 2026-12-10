class Solution:
    def trailingZeroes(self, n: int) -> int:
        c=0
        while n>0:
            q=n//5
            c+=q
            n=q
        return c
     