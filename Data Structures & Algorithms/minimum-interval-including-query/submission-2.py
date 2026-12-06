import heapq


class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        intervals = sorted(intervals, key=lambda arr: arr[0])
        queries = sorted(enumerate(queries), key=lambda arr: arr[1])

        heap = []
        result = [-1] * len(queries)

        pointer = 0
        for query_idx, query in queries:
            while pointer < len(intervals) and intervals[pointer][0] <= query:
                length = intervals[pointer][1] - intervals[pointer][0]
                heapq.heappush(heap, (length, intervals[pointer][1]))
                pointer += 1

            while heap and query > heap[0][1]:
                heapq.heappop(heap)
            
            if len(heap) != 0:
                result[query_idx] = heap[0][0] + 1
            
        return result