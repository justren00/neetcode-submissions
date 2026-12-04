class Solution:
    def jump(self, nums: List[int]) -> int:
        dp = {}
        def dfs(i):
            if i == len(nums) - 1:
                return 0 
            if i in dp:
                return dp[i]
            end = min(i + nums[i] + 1, len(nums))
            dp[i] = float('inf')
            for j in range(i + 1, end):
                dp[i] = min(dp[i], dfs(j))
            dp[i] += 1
            return dp[i]

        return dfs(0)