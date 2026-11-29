class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        dp = defaultdict(int) 
        dp[0] = 1 # 1 way to sum to 0 with first 0 nums

        for i in range(len(nums)):
            newDP = defaultdict(int)
            for total, ways in dp.items():
                newDP[total + nums[i]] += ways 
                newDP[total - nums[i]] += ways 
            dp = newDP
            
        return dp[target]