class Solution(object):
    def maximalSquare(self, matrix):
        """
        :type matrix: List[List[str]]
        :rtype: int
        """
        mx=0
        m=len(matrix)
        n=len(matrix[0])
        dp=[[0]*n for _ in range(m)]
        for i in range(m):
            for j in range(n):
                if matrix[i][j]=="0":
                    dp[i][j]=0
                elif i==0 or j==0:
                    dp[i][j]=1
                else:
                    dp[i][j]=1+min(dp[i-1][j-1],dp[i][j-1],dp[i-1][j])
        
        for r in range(m):
            mx=max(mx,max(dp[r]))
        return mx*mx