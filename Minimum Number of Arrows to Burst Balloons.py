class Solution:
    def findMinArrowShots(self, points):
        # Sort balloons by their ending coordinate
        points.sort(key=lambda x: x[1])

        arrows = 1
        arrow_position = points[0][1]

        for start, end in points[1:]:

            # Current arrow cannot burst this balloon
            if start > arrow_position:
                arrows += 1
                arrow_position = end

        return arrows