class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        if n > m:
            return False

        left = [0] * (n + 1)
        right = [0] * (n + 1)

        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1

            if j == m:
                left[i + 1] = m + 1
            else:
                j += 1
                left[i + 1] = j

        right[n] = m
        j = m - 1

        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1

            if j < 0:
                right[i] = -1
            else:
                right[i] = j
                j -= 1

        for i in range(n):
            if left[i] <= right[i + 1] - 1:
                return True

        return False
