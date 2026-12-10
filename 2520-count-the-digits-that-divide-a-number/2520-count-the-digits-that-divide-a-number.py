class Solution:
    def countDigits(self, num: int) -> int:
        original = num
        s = 0
        while num > 0:
            r = num % 10
            if original % r == 0:
                s += 1
            num = num // 10
        return s