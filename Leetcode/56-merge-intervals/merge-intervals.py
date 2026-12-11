class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        l=[]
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
       

            
        