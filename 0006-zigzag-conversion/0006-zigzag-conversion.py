class Solution(object):
    def convert(self, s, numRows):
        """
        :type s: str
        :type numRows: int
        :rtype: str
        """
        if numRows==1 or len(s)<numRows:
            return s
        ans=[""]*numRows
        r=0
        d=1

        for i in s:
            ans[r]+=i
            if r==0:
                d=1
            elif r==numRows-1:
                d=-1
            r=r+d
        return "".join(ans)
        