class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        tasks = sorted((enq, proc, i) for i, (enq, proc) in enumerate(tasks))
        res, minHeap = [], []
        time, i = tasks[0][0], 0

        while minHeap or i < len(tasks):
            while i < len(tasks) and tasks[i][0] <= time:
                heapq.heappush(minHeap, (tasks[i][1], tasks[i][2]))
                i += 1

            if minHeap:
                procTime, index = heapq.heappop(minHeap)
                time += procTime
                res.append(index)
            else:
                time = tasks[i][0]

        return res