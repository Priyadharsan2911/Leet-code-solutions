class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n, m = len(s), len(sub)
        if m > n:
            return False

        # Map each character in `sub` to the set of characters it can become
        allowed: dict[str, set[str]] = {}
        for old_ch, new_ch in mappings:
            allowed.setdefault(old_ch, set()).add(new_ch)

        for start in range(n - m + 1):
            matched = True
            for j in range(m):
                sub_ch = sub[j]
                target_ch = s[start + j]
                if sub_ch != target_ch and target_ch not in allowed.get(sub_ch, ()):
                    matched = False
                    break
            if matched:
                return True

        return False