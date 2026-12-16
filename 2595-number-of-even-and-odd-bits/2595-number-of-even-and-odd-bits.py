class Solution:
    def evenOddBit(self, n: int) -> List[int]:
        even = 0
        odd = 0
        i = 0
        while n > 0:
            r = n % 2
            if r == 1:
                if i % 2 == 0:
                    even += 1
                else:
                    odd += 1
            n = n // 2
            i += 1
        return [even, odd]