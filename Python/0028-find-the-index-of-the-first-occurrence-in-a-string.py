class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        n, m = len(haystack), len(needle)
        if m == 0:
            return 0
        if m > n:
            return -1

        # Build the longest proper prefix that is also a suffix (LPS) table.
        lps = [0] * m
        k = 0
        for i in range(1, m):
            while k > 0 and needle[i] != needle[k]:
                k = lps[k - 1]
            if needle[i] == needle[k]:
                k += 1
            lps[i] = k

        # Search haystack using the LPS table.
        k = 0
        for i in range(n):
            while k > 0 and haystack[i] != needle[k]:
                k = lps[k - 1]
            if haystack[i] == needle[k]:
                k += 1
            if k == m:
                return i - m + 1

        return -1
