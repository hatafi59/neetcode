"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        # a = sorted(intervals, key=lambda x : x.start)
        if not intervals :
            return True
        l = min(intervals, key=lambda x: x.start).start
        r = max(intervals, key=lambda x: x.end).end
        a = [0] * (r - l + 1)
        for ob in intervals:
            a[ob.start - l] += 1
            a[ob.end - l] -= 1
        c = 0
        for i in a:
            c += i
            if c>1:
                return False
        return True

        
