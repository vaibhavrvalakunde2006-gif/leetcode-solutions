class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        def sum_of_extremes(is_maximum: bool) -> int:
            stack = []
            total = 0
            n = len(nums)

            for i in range(n + 1):
                while stack and (
                    i == n
                    or (
                        nums[stack[-1]] <= nums[i]
                        if is_maximum
                        else nums[stack[-1]] >= nums[i]
                    )
                ):
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    total += nums[mid] * (mid - left) * (i - mid)

                if i < n:
                    stack.append(i)

            return total

        return sum_of_extremes(True) - sum_of_extremes(False)
