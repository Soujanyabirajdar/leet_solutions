class Solution:
    def merge(self, intervals):
        intervals.sort(key=lambda x: x[0])

        merged = []

        for interval in intervals:
            start, end = interval

            # No overlap
            if not merged or start > merged[-1][1]:
                merged.append([start, end])

            # Overlap
            else:
                merged[-1][1] = max(merged[-1][1], end)

        return merged