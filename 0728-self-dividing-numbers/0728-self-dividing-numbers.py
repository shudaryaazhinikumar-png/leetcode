class Solution:
    def selfDividingNumbers(self, left: int, right: int) -> List[int]:
        result = []

        for i in range(left, right + 1):
            num = i
            flag = True

            while num > 0:
                r = num % 10

                if r == 0 or i % r != 0:
                    flag = False
                    break

                num = num // 10

            if flag:
                result.append(i)

        return result