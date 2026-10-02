class Solution:
    def insert(self, intervals, newInterval):
        result = []

        newStart, newEnd = newInterval

        for start, end in intervals:

            # Case 1: Current interval is completely before newInterval
            if end < newStart:
                result.append([start, end])

            # Case 2: Current interval overlaps with newInterval
            elif start <= newEnd:
                newStart = min(newStart, start)
                newEnd = max(newEnd, end)

            # Case 3: Current interval is completely after newInterval
            else:
                result.append([newStart, newEnd])
                result.extend(intervals[intervals.index([start, end]):])
                return result

        # Add newInterval if it hasn't been added
        result.append([newStart, newEnd])

        return result