class Solution:
    def minFallingPathSum(self, grid: list[list[int]]) -> int:
        dp=[[0]*len(grid) for _ in range(len(grid))]
        for i in range(len(grid)):
            for j in range(len(grid)):
                if i==0:
                    dp[i][j]=grid[i][j]
                else:
                    m=float("inf")
                    for k in range(len(grid)):
                        if k!=j:
                            m=min(dp[i-1][k],m)
                    dp[i][j]=grid[i][j]+m
        return min(dp[len(grid)-1])