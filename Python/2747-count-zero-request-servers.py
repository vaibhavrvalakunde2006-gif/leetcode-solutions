from typing import List
from collections import defaultdict


class Solution:
    def countServers(self, n: int, logs: List[List[int]], x: int, queries: List[int]) -> List[int]:
        logs.sort(key=lambda log: log[1])
        sorted_queries = sorted(enumerate(queries), key=lambda item: item[1])

        freq = defaultdict(int)
        left = right = 0
        active = 0
        answer = [0] * len(queries)

        for index, query in sorted_queries:
            window_start = query - x

            while right < len(logs) and logs[right][1] <= query:
                server_id = logs[right][0]

                if freq[server_id] == 0:
                    active += 1

                freq[server_id] += 1
                right += 1

            while left < right and logs[left][1] < window_start:
                server_id = logs[left][0]
                freq[server_id] -= 1

                if freq[server_id] == 0:
                    active -= 1

                left += 1

            answer[index] = n - active

        return answer
