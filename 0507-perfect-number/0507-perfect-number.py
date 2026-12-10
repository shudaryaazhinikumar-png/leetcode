class Solution:
    def checkPerfectNumber(self, num: int) -> bool:
        if num <= 1:
            return False
        t = 1
        i = 2
        while i * i <= num:
            if num % i == 0:
                t += i
                if i != num // i:
                    t += num // i
            i += 1
        return t == num