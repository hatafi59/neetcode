class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0
        l = min(intervals, key=lambda x: x.start).start
        r = max(intervals, key=lambda x: x.end).end
        a = [0] * (r - l + 1)
        for ob in intervals:
            a[ob.start - l] += 1
            a[ob.end - l] -= 1
        t = c = 0
        for i in a:
            c += i
            t = max(t, c)
        return t