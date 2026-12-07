class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = 0
        # Track indices where we placed a food bucket
        placed = set()

        for i in range(n):
            if hamsters[i] == 'H':
                # Already fed by a bucket on the left or right?
                if (i - 1 in placed) or (i + 1 in placed):
                    continue

                # Prefer placing right (i + 1) so it can feed the next hamster too
                if i + 1 < n and hamsters[i + 1] == '.':
                    placed.add(i + 1)
                    buckets += 1
                elif i - 1 >= 0 and hamsters[i - 1] == '.':
                    placed.add(i - 1)
                    buckets += 1
                else:
                    return -1

        return buckets