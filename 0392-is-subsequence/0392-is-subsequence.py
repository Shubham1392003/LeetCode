class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        sp = st = 0
        while sp<len(s) and st < len(t):
            if s[sp]==t[st]:
                sp+=1
            st+=1
        return sp==len(s)
        