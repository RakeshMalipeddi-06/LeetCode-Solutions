from collections import deque
class Solution(object):
    def findOrder(self, numCourses, prerequisites):
        """
        :type numCourses: int
        :type prerequisites: List[List[int]]
        :rtype: List[int]
        """
        graph=[[] for _ in range(numCourses)]
        order=[0]*numCourses

        for a,b in prerequisites:
            graph[b].append(a)
            order[a]+=1
        q=deque()
        result=[]
        
        for i in range(numCourses):
            if order[i]==0:
                q.append(i)
        
        while q:
            node=q.popleft()
            result.append(node)

            for nei in graph[node]:
                order[nei]-=1
                if order[nei]==0:
                    q.append(nei)
            
        
        if len(result)!=numCourses:
            return []
        
        return result


        