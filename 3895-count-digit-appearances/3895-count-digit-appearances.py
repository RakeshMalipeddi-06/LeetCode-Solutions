class Solution(object):
    def countDigitOccurrences(self, nums, digit):
        """
        :type nums: List[int]
        :type digit: int
        :rtype: int
        """
        count=0
        for num in nums:
            while num>0:
                d=num%10
                if d==digit:
                    count+=1
                num=num//10
        return count
        