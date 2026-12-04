import math
import heapq
class Solution:
    def maxKelements(self, nums: List[int], k: int) -> int:
        
        res = 0
        nums.sort(reverse = True)
        i = 0
        heap = []
        
        for num in nums:
            heapq.heappush(heap, -num)
        
        while i < k:
            cur = math.ceil((-heap[0]) / 3)
            res += (- heapq.heappop(heap))
            heapq.heappush(heap, -cur)
            i += 1
        
        return res

        


            


