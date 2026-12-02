import heapq
from typing import List

class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        # Pair capital and profits, then sort by required capital ascending
        projects = sorted(zip(capital, profits))
        
        max_profit_heap = []
        i = 0
        n = len(projects)
        
        for _ in range(k):
            # Push all projects we can currently afford into the max-heap
            while i < n and projects[i][0] <= w:
                heapq.heappush(max_profit_heap, -projects[i][1])
                i += 1
            
            # If no projects are affordable, we cannot proceed further
            if not max_profit_heap:
                break
                
            # Select the affordable project with the maximum profit
            w += -heapq.heappop(max_profit_heap)
            
        return w
