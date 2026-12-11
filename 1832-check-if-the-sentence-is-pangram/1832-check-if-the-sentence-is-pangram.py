class Solution(object):
    def checkIfPangram(self, sentence):
        """
        :type sentence: str
        :rtype: bool
        """
        s=set()
        for ss in sentence:
            s.add(ss)
        
        return len(s)==26
        