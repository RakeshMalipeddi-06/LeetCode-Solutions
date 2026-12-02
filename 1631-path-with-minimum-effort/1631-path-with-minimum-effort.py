import heapq
class Solution(object):
    def minimumEffortPath(self, heights):
        """
        :type heights: List[List[int]]
        :rtype: int
        """
        m=len(heights)
        n=len(heights[0])

        dist=[[float('inf')]*n for _ in range(m)]
        dist[0][0]=0

        heap=[(0,0,0)]
        directions=[(0,-1),(1,0),(0,1),(-1,0)]
        while heap:
            curr_eff,r,c=heapq.heappop(heap)
            if curr_eff>dist[r][c]:
                continue

            if r==m-1 and c==n-1:
                return curr_eff
            
            for dr,dc in directions:
                nr=dr+r
                nc=dc+c

                if 0<=nr<m and 0<=nc<n:
                    edge_diff=abs(heights[nr][nc]-heights[r][c])
                    new_eff=max(curr_eff,edge_diff)

                    if new_eff<dist[nr][nc]:
                        dist[nr][nc]=new_eff
                        heapq.heappush(heap,(new_eff,nr,nc))
        
        return -1
        