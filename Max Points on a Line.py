from collections import defaultdict
from math import gcd

class Solution:
    def maxPoints(self, points: List[List[int]]) -> int:

        n = len(points)

        if n <= 2:
            return n

        result = 0

        for i in range(n):

            slopes = defaultdict(int)
            duplicates = 0
            current_max = 0

            for j in range(i + 1, n):

                dx = points[j][0] - points[i][0]
                dy = points[j][1] - points[i][1]

                if dx == 0 and dy == 0:
                    duplicates += 1
                    continue

                g = gcd(dx, dy)

                dx //= g
                dy //= g

                if dx < 0:
                    dx = -dx
                    dy = -dy

                elif dx == 0:
                    dy = 1

                slopes[(dx, dy)] += 1

                current_max = max(current_max, slopes[(dx, dy)])

            result = max(result, current_max + duplicates + 1)

        return result