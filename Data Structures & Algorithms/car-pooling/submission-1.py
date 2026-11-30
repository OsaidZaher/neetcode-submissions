class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:

        trips = sorted(trips, key =lambda x:x[1])
        minHeap = []
        currCapacity = 0

        for t in trips:
            cap, start, end = t
            while minHeap and minHeap[0][0] <= start:
                currCapacity -= minHeap[0][1] 
                heapq.heappop(minHeap)
            currCapacity += cap
            if currCapacity > capacity:
                return False
            heapq.heappush(minHeap, [end, cap])
        return True 
        