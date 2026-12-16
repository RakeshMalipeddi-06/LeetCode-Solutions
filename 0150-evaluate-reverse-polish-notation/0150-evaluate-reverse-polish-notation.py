class Solution(object):
    def evalRPN(self, tokens):
        """
        :type tokens: List[str]
        :rtype: int
        """
        s=[]
        for i in tokens:
            if i=="+":
                sec=s.pop()
                fst=s.pop()
                s.append(fst+sec)
            elif i =="*":
                sec=s.pop()
                fst=s.pop()
                s.append(fst*sec)
            elif i=="/":
                sec=s.pop()
                fst=s.pop()
                s.append(int(float(fst)/int(sec)))
            elif i=="-":
                sec=s.pop()
                fst=s.pop()
                s.append(fst-sec)
            else:
                s.append(int(i))
        
        return s[-1]
        
        