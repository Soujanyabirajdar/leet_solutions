class Solution:
    def hIndex(self, citations: List[int]) -> int:
        n = len(citations)
        # count[i] = number of papers with exactly i citations, capped at n
        count = [0] * (n + 1)
        for c in citations:
            count[min(c, n)] += 1

        # walk down from n citations to 0, tracking papers with >= h citations
        total = 0
        for h in range(n, -1, -1):
            total += count[h]
            if total >= h:
                return h
        return 0