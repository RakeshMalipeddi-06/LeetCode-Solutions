class Solution(object):
    def reverseBits(self, n):
        """
        :type n: int
        :rtype: int
        """
        b=format(n,'032b')
        return int(b[::-1],2)
        