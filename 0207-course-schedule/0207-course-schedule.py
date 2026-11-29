class Solution(object):
    def canFinish(self, numCourses, prerequisites):
        """
        :type numCourses: int
        :type prerequisites: List[List[int]]
        :rtype: bool
        """
        graph=[[] for _ in range(numCourses)]
        for u,v in prerequisites:
            graph[u].append(v)
        
        def dfs(node):
            visited[node]=True
            path[node]=True

            for nei in graph[node]:
                if not visited[nei]:
                    if dfs(nei):
                        return True
                elif path[nei]:
                    return True
            
            path[node]=False
            return False
        
        path=[False]*numCourses
        visited=[False]*numCourses
        for i in range(numCourses):
            if dfs(i):
                return False
        
        return True

            
        