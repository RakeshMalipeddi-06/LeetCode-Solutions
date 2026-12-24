class Solution(object):
    def cherryPickup(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        n=len(grid)
        dp=[[[float('-inf')]*n for _ in range(n)] for _ in range(n)]
        dp[0][0][0]=grid[0][0]
        for r1 in range(n):
            for c1 in range(n):
                for r2 in range(n):
                    if c1==0 and r1==0 and r2==0:
                        continue
                    c2=r1+c1-r2
                    if c2<0 or c2>=n:
                        continue
                    if grid[r1][c1]==-1 or grid[r2][c2]==-1:
                        continue
                    best=max(
                        dp[r1-1][c1][r2-1] if r1>0 and r2>0 else float('-inf'),
                        dp[r1-1][c1][r2] if r1>0 else float('-inf'),
                        dp[r1][c1-1][r2-1] if c1>0 and r2>0 else float('-inf'),
                        dp[r1][c1-1][r2] if c1>0 else float('-inf')
                    )
                    ch=grid[r1][c1]
                    if r1!=r2 or c1!=c2:
                        ch=ch+grid[r2][c2]
                    dp[r1][c1][r2]=ch+best
        return max(0,dp[n-1][n-1][n-1])
                    