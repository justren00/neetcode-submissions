class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda row: row[0]) 

        res = []
        res.append(intervals[0]) 

        for i in range(1, len(intervals)):
            if res[len(res) - 1][1] >= intervals[i][0]:
                res[len(res) - 1][1] = max(
                    res[len(res) - 1][1], 
                    intervals[i][1]
                )
            else:
                res.append(intervals[i])
        
        return res

