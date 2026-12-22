class Solution(object):
    def rob(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if len(nums)==1:
            return nums[0]
        def sub(a):
            n=len(a)
            if n==0:
                return 0
            if n==1:
                return a[0]
            dp=[0]*n
            dp[0]=a[0]
            dp[1]=max(a[0],a[1])
            for i in range(2,n):
                dp[i]=max(a[i]+dp[i-2],dp[i-1])
            return dp[n-1]
        
        return max(sub(nums[:-1]),sub(nums[1:]))
        