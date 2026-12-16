class Solution(object):
    def dailyTemperatures(self, temperatures):
        """
        :type temperatures: List[int]
        :rtype: List[int]
        """
        n=len(temperatures)
        r=[0]*n
        for i in range(n-1,-1,-1):
            j=i+1
            while j<n:
                if temperatures[j]>temperatures[i]:
                    r[i]=j-i
                    break
                if r[j]==0:
                    break
                j=j+r[j]
        return r                
        