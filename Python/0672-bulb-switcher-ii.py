class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        n = min(n, 3)
        visible = (1 << n) - 1
        # bit 0 = bulb 1, bit 1 = bulb 2, bit 2 = bulb 3
        buttons = [0b111, 0b010, 0b101, 0b001]

        states = set()
        for mask in range(16):
            k = bin(mask).count("1")
            if k > presses or (presses - k) % 2:
                continue

            state = 0
            for i in range(4):
                if mask & (1 << i):
                    state ^= buttons[i]

            states.add(state & visible)

        return len(states)
