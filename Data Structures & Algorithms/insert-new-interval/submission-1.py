class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        result =[]
        s=newInterval[0]
        e=newInterval[1]
        for i in range(len(intervals)):
            if e < intervals[i][0]:
                result.append([s,e])
                return result+intervals[i:]
            elif s>intervals[i][1]:
                result.append(intervals[i])
            else :
                s=min(s,intervals[i][0])
                e=max(e,intervals[i][1])

        result.append([s,e])
        return result

        
        
        
        