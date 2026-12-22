from typing import List

class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        def solve(lo, hi):
            if lo == hi:
                x = nums[lo]
                return x, x, x, x  # total, prefix, suffix, best

            mid = (lo + hi) // 2
            lt, lp, ls, lb = solve(lo, mid)
            rt, rp, rs, rb = solve(mid + 1, hi)

            total = lt + rt
            prefix = max(lp, lt + rp)
            suffix = max(rs, rt + ls)
            best = max(lb, rb, ls + rp)

            return total, prefix, suffix, best

        return solve(0, len(nums) - 1)[3]
