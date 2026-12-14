class Solution(object):
    def shuffle(self, nums, n):
        """
        :type nums: List[int]
        :type n: int
        :rtype: List[int]
        """
        a=nums[:n]
        b=nums[n:]
        r=[]
        for i in range(n):
            r.append(a[i])
            r.append(b[i])
        return r

        
        