class Solution:
    def fullJustify(self, words: list[str], maxWidth: int) -> list[str]:
        result = []
        i = 0
        n = len(words)

        while i < n:
            j = i
            line_length = 0

            # Greedily fit as many words as possible
            while j < n and line_length + len(words[j]) + (j - i) <= maxWidth:
                line_length += len(words[j])
                j += 1

            gaps = j - i - 1
            spaces = maxWidth - line_length

            # Last line or single-word line: left justified
            if j == n or gaps == 0:
                line = " ".join(words[i:j])
                line += " " * (maxWidth - len(line))
            else:
                space_per_gap = spaces // gaps
                extra_spaces = spaces % gaps

                parts = []

                for k in range(i, j - 1):
                    parts.append(words[k])
                    count = space_per_gap

                    if k - i < extra_spaces:
                        count += 1

                    parts.append(" " * count)

                parts.append(words[j - 1])
                line = "".join(parts)

            result.append(line)
            i = j

        return result