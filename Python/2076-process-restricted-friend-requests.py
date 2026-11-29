from typing import List


class Solution:
    def friendRequests(
        self, n: int, restrictions: List[List[int]], requests: List[List[int]]
    ) -> List[bool]:
        parent = list(range(n))
        size = [1] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            root_x = find(x)
            root_y = find(y)

            if root_x == root_y:
                return

            if size[root_x] < size[root_y]:
                root_x, root_y = root_y, root_x

            parent[root_y] = root_x
            size[root_x] += size[root_y]

        result = []

        for u, v in requests:
            root_u = find(u)
            root_v = find(v)

            if root_u == root_v:
                result.append(True)
                continue

            can_be_friends = True

            for x, y in restrictions:
                root_x = find(x)
                root_y = find(y)

                if (root_x == root_u and root_y == root_v) or (
                    root_x == root_v and root_y == root_u
                ):
                    can_be_friends = False
                    break

            if can_be_friends:
                union(root_u, root_v)
                result.append(True)
            else:
                result.append(False)

        return result
