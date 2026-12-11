class Solution(object):
    def myAtoi(self, s):
        """
        :type s: str
        :rtype: int
        """

        i=0
        n=len(s)
        sign=1
        ans=0
        while i<n and s[i]==" ":
            i=i+1
        if i<n and s[i]=="-":
            sign=-1
            i=i+1
        elif i<n and s[i]=="+":
            sign=1
            i=i+1
        while i<n and s[i].isdigit():
            ans=ans*10+int(s[i])
            i=i+1
        ans*=sign
        if ans<-2**31:
            return -2**31
        if ans>2**31-1:
            return 2**31-1
        return ans
        
        