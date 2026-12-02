from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        size = [1] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            x = find(x)
            y = find(y)

            if x == y:
                return

            if size[x] < size[y]:
                x, y = y, x

            parent[y] = x
            size[x] += size[y]

        for a, b in pairs:
            union(a, b)

        groups = defaultdict(list)

        for i in range(n):
            groups[find(i)].append(i)

        result = list(s)

        for indices in groups.values():
            chars = sorted(s[i] for i in indices)

            for i, char in zip(indices, chars):
                result[i] = char

        return "".join(result)