class Solution(object):
    def mostWordsFound(self, sentences):
        """
        :type sentences: List[str]
        :rtype: int
        """
        m=0
        for s in sentences:
            l=s.split()
            m=max(m,len(l))
        
        return m
        