class Solution:
    def secondHighest(self, s: str) -> int:
        ans = set()
        for ch in s:
            if ch in "1234567890":
                ans.add(int(ch))
        return sorted(ans)[-2] if len(ans) > 1 else -1