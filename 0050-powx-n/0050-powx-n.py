class Solution(object):
    def myPow(self, x, n):
        neg= n<0
        n=abs(n)
        ans = 1.0
        while n > 0:
            if n % 2 == 1:
                ans *= x

            x *= x
            n //= 2

        if neg:
            return 1/ans
        
        return ans
        