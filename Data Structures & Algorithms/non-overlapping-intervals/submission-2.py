class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals = sorted(intervals, key=lambda arr: arr[1], reverse=False)

        result = 0
        curr_end = -50001
        for start_time, end_time in intervals:
            if start_time >= curr_end:
                result += 1
                curr_end = end_time
        return len(intervals) - result