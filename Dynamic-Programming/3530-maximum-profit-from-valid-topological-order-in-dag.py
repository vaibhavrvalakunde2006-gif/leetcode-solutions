import numpy as np

class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        pre = [0] * n
        for u, v in edges:
            pre[v] |= 1 << u

        size = 1 << n
        pc = np.zeros(size, dtype=np.int8)
        for i in range(n):
            pc[1 << i : 2 << i] = pc[: 1 << i] + 1

        dp = np.full(size, -1, dtype=np.int32)
        dp[0] = 0

        for k in range(n):
            masks = np.flatnonzero((pc == k) & (dp >= 0))
            for v in range(n):
                bit = 1 << v
                m = masks[((masks & bit) == 0) & ((masks & pre[v]) == pre[v])]
                nxt = m | bit
                dp[nxt] = np.maximum(dp[nxt], dp[m] + score[v] * (k + 1))

        return int(dp[-1])
