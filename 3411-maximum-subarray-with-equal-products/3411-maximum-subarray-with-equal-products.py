import math

class Solution:
    def maxLength(self, nums: List[int]) -> int:

        maximum = 0
        n = len(nums)

        for i in range(n):

            product = 1
            gcd_value = 0
            lcm_value = 1

            for j in range(i, n):

                product = product * nums[j]

                gcd_value = math.gcd(gcd_value, nums[j])

                lcm_value = (lcm_value * nums[j]) // math.gcd(lcm_value, nums[j])

                if product == gcd_value * lcm_value:
                    maximum = max(maximum, j - i + 1)

        return maximum
