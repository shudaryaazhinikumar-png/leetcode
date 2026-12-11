class Solution:
    def nthUglyNumber(self, n: int) -> int:
        ugly = [1]
        a = 0
        b = 0
        c = 0
        for i in range(1, n):
            x = ugly[a] * 2
            y = ugly[b] * 3
            z = ugly[c] * 5
            next_num = min(x, y, z)
            ugly.append(next_num)
            if next_num == x:
                a += 1
            if next_num == y:
                b += 1
            if next_num == z:
                c += 1
        return ugly[-1]