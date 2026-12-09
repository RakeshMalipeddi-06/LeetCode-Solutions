class Solution(object):
    def sumOfTheDigitsOfHarshadNumber(self, x):
        """
        :type x: int
        :rtype: int
        """
        n=x
        s=0
        while x>0:
            d=x%10
            s=s+d
            x=x//10
        if n%s==0:
            return s
        else:
            return -1        