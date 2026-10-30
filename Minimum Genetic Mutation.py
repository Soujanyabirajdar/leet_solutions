from collections import deque

class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: list[str]) -> int:
        if startGene == endGene:
            return 0

        bank = set(bank)

        if endGene not in bank:
            return -1

        queue = deque([(startGene, 0)])
        visited = {startGene}
        genes = ['A', 'C', 'G', 'T']

        while queue:
            current, mutations = queue.popleft()

            if current == endGene:
                return mutations

            for i in range(8):
                for gene in genes:
                    if current[i] == gene:
                        continue

                    mutated = current[:i] + gene + current[i + 1:]

                    if mutated in bank and mutated not in visited:
                        visited.add(mutated)
                        queue.append((mutated, mutations + 1))

        return -1