class Solution:
    def predictTheWinner(self, nums: List[int]) -> bool:
        n = len(nums)
        dp = [[0] * n for i in range(n)]
        for i in range(n):
            dp[i][i] = nums[i]
        for length in range(2, n + 1):
            for left in range(n - length + 1):
                right = left + length - 1
                choice1 = nums[left] - dp[left + 1][right]
                choice2 = nums[right] - dp[left][right - 1]
                dp[left][right] = max(choice1, choice2)
        return dp[0][n - 1] >= 0
