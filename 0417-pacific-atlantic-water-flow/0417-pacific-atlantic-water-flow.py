class Solution(object):
    def pacificAtlantic(self, heights):
        """
        :type heights: List[List[int]]
        :rtype: List[List[int]]
        """
        row=len(heights)
        col=len(heights[0])
        directions=[(1,0),(0,1),(-1,0),(0,-1)]

        pacific=[[False]*col for _ in range(row)]
        atlantic=[[False]*col for _ in range(row)]


        def dfs(r,c,visited):
            visited[r][c]=True

            for dr,dc in directions:
                nr=dr+r
                nc=dc+c

                if (0<=nr<row and 0<=nc<col and not visited[nr][nc] and heights[nr][nc]>=heights[r][c]):
                    dfs(nr,nc,visited)


        

        for c in range(col):
            dfs(0,c,pacific)
        for r in range(row):
            dfs(r,0,pacific)
        for c in range(col):
            dfs(row-1,c,atlantic)
        for r in range(row):
            dfs(r,col-1,atlantic)
        
        result=[]
        for r in range(row):
            for c in range(col):
                if pacific[r][c] and atlantic[r][c]:
                    result.append((r,c))
        
        return result



        