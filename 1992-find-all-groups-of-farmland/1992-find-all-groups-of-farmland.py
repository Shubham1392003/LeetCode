class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m = len(land)
        n = len(land[0])

        result = []

        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        def dfs(i, j, r2, c2):
            land[i][j] = 0

            r2[0] = max(r2[0], i)
            c2[0] = max(c2[0], j)

            for di, dj in directions:
                i_ = i + di
                j_ = j + dj

                if (0 <= i_ < m and 0 <= j_ < n
                        and land[i_][j_] == 1):
                    dfs(i_, j_, r2, c2)

        for i in range(m):
            for j in range(n):

                if land[i][j] == 1:
                    r1 = i
                    c1 = j

                    r2 = [i]
                    c2 = [j]

                    dfs(i, j, r2, c2)

                    result.append([r1, c1, r2[0], c2[0]])

        return result