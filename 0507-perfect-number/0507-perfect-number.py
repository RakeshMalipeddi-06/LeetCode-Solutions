class Solution(object):
    def checkPerfectNumber(self, num):
        """
        :type num: int
        :rtype: bool
        """
        if num<=1:
            return False
        s=1
        l=int(num**0.5)
        for i in range(2,l+1):
            if num%i==0:
                s=s+i

                pair=num//i
                if pair!=i:
                    s=s+pair
        
        return s==num

        