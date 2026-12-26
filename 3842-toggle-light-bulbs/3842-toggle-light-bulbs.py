class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        bulbs.sort()
        i = 0
        ans = []

        while i < len(bulbs):
            count = 1
            while i + 1 < len(bulbs) and bulbs[i] == bulbs[i+1]:
                count += 1
                i += 1

            if count % 2 != 0:
                ans.append(bulbs[i])

            i += 1

        return ans