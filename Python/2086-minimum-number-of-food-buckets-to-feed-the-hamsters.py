class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        buckets = 0
        n = len(hamsters)

        for i in range(n):
            if hamsters[i] == 'H':
                if i > 0 and hamsters[i - 1] == 'B':
                    continue

                if i + 1 < n and hamsters[i + 1] == '.':
                    hamsters = hamsters[:i + 1] + 'B' + hamsters[i + 2:]
                elif i > 0 and hamsters[i - 1] == '.':
                    hamsters = hamsters[:i - 1] + 'B' + hamsters[i:]
                else:
                    return -1

                buckets += 1

        return buckets
