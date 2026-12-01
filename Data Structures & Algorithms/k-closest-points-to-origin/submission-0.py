import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        #Min-heap
        # for x, y in points:
        #     dist = (x * x) + (y * y)
        #     heap.append((dist, [x,y]))
        # heapq.heapify(heap)
        # res = []
        # for _ in range(0,k):
        #     dist, point = heapq.heappop(heap)
        #     res.append(point)
        # return res

        #max-heap
        for x, y in points:
            dist = x * x + y * y
            heapq.heappush(heap, (-dist, [x, y]))
            if len(heap) > k:
                heapq.heappop(heap)
        return [point for dist, point in heap]