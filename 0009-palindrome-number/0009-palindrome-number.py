class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        if x<0:
            return False
        original=x
        rev=0
        while x>0:
            d=x%10
            rev=rev*10+d
            x=x//10
        
        return rev==original
        