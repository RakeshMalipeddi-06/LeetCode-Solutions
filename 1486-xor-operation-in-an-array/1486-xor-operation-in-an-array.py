class Solution(object):
    def xorOperation(self, n, start):
        """
        :type n: int
        :type start: int
        :rtype: int
        """
        a=[]
        xor=0
        for i in range(n):
            a.append(start+2*i)
            xor^=a[i]
        return xor
        

        