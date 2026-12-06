class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        a = sorted(intervals, key=lambda x: x[1])
        end = a[0][1]
        t = 0
        # [1,2],[1,4],[2,4]
        for s, e in a[1:]:
            if s < end:
                t += 1
            else:
                end = e
        return t