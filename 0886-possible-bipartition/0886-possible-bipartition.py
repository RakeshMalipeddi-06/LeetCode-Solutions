class Solution(object):
    def possibleBipartition(self, n, dislikes):
        """
        :type n: int
        :type dislikes: List[List[int]]
        :rtype: bool
        """
        graph=[[] for _ in range(n+1)]

        for u,v in dislikes:
            graph[u].append(v)
            graph[v].append(u)
        
        colors=[-1]*(n+1)
        def dfs(node,curr):
            colors[node]=curr

            for nei in graph[node]:
                if colors[nei]==-1:
                    if not dfs(nei,1-curr):
                        return False
                elif colors[nei]==colors[node]:
                    return False
            return True
        
        for i in range(n+1):
            if colors[i]==-1:
                if not dfs(i,0):
                    return False

        return True        