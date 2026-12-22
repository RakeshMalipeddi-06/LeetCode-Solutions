class Solution(object):
    def deleteAndEarn(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        points=[0]*(max(nums)+1)
        for i in nums:
            points[i]+=i
                
        n=len(points)
        if n==1:
            return 0
        
        dp=[0]*n
        dp[0]=points[0]
        dp[1]=max(points[0],points[1])
        for i in range(2,n):
            dp[i]=max(points[i]+dp[i-2],dp[i-1])
        
        return dp[-1]
        