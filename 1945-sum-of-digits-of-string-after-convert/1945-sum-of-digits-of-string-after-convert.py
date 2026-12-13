class Solution:
    def getLucky(self, s: str, k: int) -> int:
        num = ""
        for i in s:
            num += str(ord(i) - 96)
        for i in range(k):
            total = 0
            for j in num:
                total += int(j)
            num = str(total)
        return int(num)