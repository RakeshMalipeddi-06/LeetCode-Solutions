class Solution(object):
    def reverseWords(self, s):
        """
        :type s: str
        :rtype: str
        """
        L=s.split()
        ans=[]
        for i in L:
            ans.append(i[::-1])
        
        return " ".join(ans)
        