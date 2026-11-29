from typing import List

class Solution:
    def friendRequests(self, n: int, restrictions: List[List[int]], requests: List[List[int]]) -> List[bool]:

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

        result = []

        for u, v in requests:
            pu = find(u)
            pv = find(v)

            if pu == pv:
                result.append(True)
                continue

            allowed = True

            for x, y in restrictions:
                px = find(x)
                py = find(y)

                if (px == pu and py == pv) or \
                   (px == pv and py == pu):
                    allowed = False
                    break

            if allowed:
                union(u, v)

            result.append(allowed)

        return result