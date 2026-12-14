import heapq
class Solution(object):
    def sortPeople(self, names, heights):
        """
        :type names: List[str]
        :type heights: List[int]
        :rtype: List[str]
        """
        heap=[]
        l=len(names)
        for i in range(l):
            heapq.heappush(heap,(-heights[i],names[i]))
        
        ans=[]
        while heap:
            h,n=heapq.heappop(heap)
            ans.append(n)
        return ans
        