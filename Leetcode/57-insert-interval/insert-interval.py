class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        l=[]
        intervals.append(newInterval)
        intervals.sort()
        start=intervals[0][0]
        end=intervals[0][1]
        for i in range(1,len(intervals)):
            if intervals[i][0]<=end:
                end=max(end,intervals[i][1])
            else:
                l.append([start,end])
                start=intervals[i][0]
                end=intervals[i][1]
        l.append([start,end])
        return l