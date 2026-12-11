class Solution:
    def toHex(self, num: int) -> str:
        if num == 0:
            return "0"
        num = num & 0xffffffff
        hexa = "0123456789abcdef"
        result = ""
        while num > 0:
            r = num % 16
            result = hexa[r] + result
            num = num // 16
        return result