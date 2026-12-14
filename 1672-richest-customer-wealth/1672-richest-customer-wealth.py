class Solution(object):
    def maximumWealth(self, accounts):
        """
        :type accounts: List[List[int]]
        :rtype: int
        """
        m=0
        n=len(accounts)
        for a in accounts:
            s=sum(a)
            m=max(s,m)
        return m
        