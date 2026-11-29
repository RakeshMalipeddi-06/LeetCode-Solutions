class Solution(object):
    def findRedundantConnection(self, edges):
        """
        :type edges: List[List[int]]
        :rtype: List[int]
        """
        n=len(edges)
        graphs=[[] for _ in range(n+1)]

        def dfs(node,target,visited):
            if node==target:
                return True
            
            visited[node]=True

            for nei in graphs[node]:
                if not visited[nei]:
                    if dfs(nei,target,visited):
                        return True
            
            return False
        for u,v in edges:
            visited=[False]*(n+1)

            if dfs(u,v,visited):
                return [u,v]
            
            graphs[u].append(v)
            graphs[v].append(u)
        
        return []