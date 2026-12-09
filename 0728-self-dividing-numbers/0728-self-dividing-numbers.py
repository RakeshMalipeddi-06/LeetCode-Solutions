class Solution(object):
    def selfDividingNumbers(self, left, right):
        """
        :type left: int
        :type right: int
        :rtype: List[int]
        """
        r=[]
        for i in range(left,right+1):
            temp=i
            valid=True
            while temp>0:
                d=temp%10
                if d==0 or i%d!=0:
                    valid=False
                    break
                temp=temp//10
            if valid:
                r.append(i)
        
        return r
                
            

        
        
