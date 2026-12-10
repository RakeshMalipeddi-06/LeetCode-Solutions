class Solution(object):
    def arrayChange(self, nums, operations):
        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """
        D={}
        for i in range(len(nums)):
            D[nums[i]]=i
        for o,n in operations:
            ind=D[o]
            nums[ind]=n

            D[n]=D.pop(o)
        
        return nums
        
        


        