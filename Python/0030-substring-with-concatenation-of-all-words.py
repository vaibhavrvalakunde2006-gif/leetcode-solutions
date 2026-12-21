from collections import Counter


class Solution:
    def findSubstring(self, s: str, words: list[str]) -> list[int]:
        n = len(s)
        k = len(words)
        w = len(words[0])
        total = k * w
        if total > n:
            return []

        need = Counter(words)
        res = []

        for start in range(w):
            left = start
            count = 0
            seen = Counter()

            for right in range(start, n - w + 1, w):
                word = s[right : right + w]

                if word in need:
                    seen[word] += 1
                    count += 1

                    while seen[word] > need[word]:
                        seen[s[left : left + w]] -= 1
                        left += w
                        count -= 1

                    if count == k:
                        res.append(left)
                        seen[s[left : left + w]] -= 1
                        left += w
                        count -= 1
                else:
                    seen.clear()
                    count = 0
                    left = right + w

        return res
