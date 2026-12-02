from typing import List

class Solution:
    def minOperations(self, nums: List[int], x: int, k: int) -> int:
        n = len(nums)

        # Coordinate compression
        values = sorted(set(nums))
        m = len(values)
        rank = {v: i + 1 for i, v in enumerate(values)}

        # Fenwick trees for counts and sums
        count = [0] * (m + 1)
        total = [0] * (m + 1)

        def update(tree, i, delta):
            while i <= m:
                tree[i] += delta
                i += i & -i

        def query(tree, i):
            result = 0
            while i > 0:
                result += tree[i]
                i -= i & -i
            return result

        def get_median():
            target = (x + 1) // 2
            idx = 0
            bit = 1 << (m.bit_length() - 1)

            while bit:
                nxt = idx + bit
                if nxt <= m and count[nxt] < target:
                    idx = nxt
                    target -= count[nxt]
                bit >>= 1

            return values[idx]

        def window_cost(median):
            idx = rank[median]

            left_count = query(count, idx)
            left_sum = query(total, idx)

            all_count = query(count, m)
            all_sum = query(total, m)

            right_count = all_count - left_count
            right_sum = all_sum - left_sum

            return (
                median * left_count - left_sum
                + right_sum - median * right_count
            )

        # Calculate the cost of every window of size x
        costs = []

        for i in range(n):
            pos = rank[nums[i]]
            update(count, pos, 1)
            update(total, pos, nums[i])

            if i >= x:
                old = nums[i - x]
                pos = rank[old]
                update(count, pos, -1)
                update(total, pos, -old)

            if i >= x - 1:
                median = get_median()
                costs.append(window_cost(median))

        # DP: minimum cost to select j windows
        # prev[i] = minimum cost using j-1 windows
        INF = float('inf')
        prev = [0] * (n + 1)

        for j in range(1, k + 1):
            curr = [INF] * (n + 1)

            for i in range(1, n + 1):
                curr[i] = curr[i - 1]

                if i >= x:
                    cost = costs[i - x]

                    if prev[i - x] != INF:
                        curr[i] = min(
                            curr[i],
                            prev[i - x] + cost
                        )

            prev = curr

        return prev[n]
