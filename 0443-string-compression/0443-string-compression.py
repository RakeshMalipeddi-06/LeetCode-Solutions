class Solution(object):
    def compress(self, chars):
        """
        :type chars: List[str]
        :rtype: int
        """
        n=len(chars)
        L=[]
        c=1
        for i in range(1,n+1):
            if i<n and chars[i]==chars[i-1]:
                c=c+1
            else:
                L.append(chars[i-1])
                if c>1:
                    L.extend(str(c))
                c=1
        chars[:]=L
        return len(L)
            

        