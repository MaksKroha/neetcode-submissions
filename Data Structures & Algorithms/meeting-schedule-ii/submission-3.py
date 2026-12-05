"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

import heapq


class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0

        intervals = sorted(intervals, key=lambda obj: obj.start)
        heap = [-1]
        
        for obj in intervals:
            if obj.start < heap[0]:
                heapq.heappush(heap, obj.end)
            else:
                heapq.heappop(heap)
                heapq.heappush(heap, obj.end)
        return len(heap)