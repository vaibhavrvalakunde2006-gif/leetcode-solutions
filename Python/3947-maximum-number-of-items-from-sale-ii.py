from typing import List


class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)

        # Find maximum factor and minimum price
        max_factor = max(factor for factor, price in items)
        min_price = min(price for factor, price in items)

        # Count frequency of each factor
        freq = [0] * (max_factor + 1)

        for factor, price in items:
            freq[factor] += 1

        # Calculate the number of free-item opportunities
        gain = [0] * (max_factor + 1)

        for f in range(1, max_factor + 1):
            total = 0

            for multiple in range(f, max_factor + 1, f):
                total += freq[multiple]

            gain[f] = total - 1

        # Sort items by price
        items.sort(key=lambda x: x[1])

        ans = 0

        # Buy items that provide two copies per purchase
        for factor, price in items:
            if price > 2 * min_price:
                break

            count = gain[factor]

            if count <= 0:
                continue

            take = min(count, budget // price)

            ans += take * 2
            budget -= take * price

        # Spend remaining budget on the cheapest item
        ans += budget // min_price

        return ans
