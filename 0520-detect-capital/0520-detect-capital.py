class Solution(object):
    def detectCapitalUse(self, word):
        """
        :type word: str
        :rtype: bool
        """
        cap=True
        low=True
        mid=False
        if word[0].isupper() and word[1:].islower():
            mid=True
        for w in word:
            if w.islower():
                cap=False
            if w.isupper():
                low=False
        
        return cap or low or mid
        