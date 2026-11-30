'''
- you are given an array tasks where each value is a tuple where tasks[i] = processingTime[i],enqueueTime[i]
- cpu processes one task at a time, 
it processes the task that has the least processing time
- it processes the tasks if it is idle
- return the order in which the cpu will process a task
- if tasks are the same processing time it will take the time 

--

based off of the value with the smallest first  value in tuple i add its index to result
same exact concept but now we have a task completion variable that increments when a task is completed

--
minHeap pops smallest value based off of first index
hashMap = {index: tuple} return index to res
heap = {[values], index}

Input: tasks = [,[2,1],[3,3],[4,1],[4,4],[5,2]]

Output: [3,4,2,0,1]


'''



class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:

        tasks = sorted((enq,proc,i) for i, (enq,proc) in enumerate(tasks))

        minHeap, res = [],[]
        i, time = 0, tasks[0][0]

        while minHeap or i < len(tasks):
            while i < len(tasks) and tasks[i][0] <= time:
                heapq.heappush(minHeap, (tasks[i][1], tasks[i][2]))
                i+=1

            if not minHeap:
                time = tasks[i][0]
            else:
                procTime, index = heapq.heappop(minHeap)
                time += procTime
                res.append(index)

        return res

        