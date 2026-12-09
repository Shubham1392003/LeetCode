class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        n = len(s)
        m = len(sub)

        hm = {}

        for a, b in mappings:
            hm.setdefault(a, []).append(b)

        for i in range(n - m + 1):
            flag = True

            for j in range(m):
                if s[i + j] == sub[j]:
                    continue
                elif sub[j] in hm and s[i + j] in hm[sub[j]]:
                    continue
                else:
                    flag = False
                    break

            if flag:
                return True

        return False