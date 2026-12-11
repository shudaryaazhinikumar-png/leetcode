class Solution:
    def countPrimeSetBits(self, left: int, right: int) -> int:
        c = 0
        for i in range(left, right + 1):
            b = bin(i)[2:]
            s = b.count('1')
            if s == 2 or s == 3 or s == 5 or s == 7 or s == 11 or s == 13 or s == 17 or s == 19:
                c += 1
        return c