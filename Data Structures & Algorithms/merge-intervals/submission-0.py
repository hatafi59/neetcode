class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if not intervals:
            return []

        intervals = sorted(intervals, key=lambda x: x[0])
        merged = [intervals[0]]
        for i in range(1,len(intervals)):
            prv=merged[-1]
            cur=intervals[i]
            if cur[0] > prv[1]:
                merged.append(cur)
                continue
            prv=[min(prv[0],cur[0]),max(prv[1],cur[1])]
            merged[-1]=prv
            # print(prv)
        return merged

        