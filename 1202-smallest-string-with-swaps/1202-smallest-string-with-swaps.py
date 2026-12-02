class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)

        parent = list(range(n))
        rank = [0] * n

        def find(x):
            if x != parent[x]:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            x_parent = find(x)
            y_parent = find(y)

            if x_parent == y_parent:
                return

            if rank[x_parent] > rank[y_parent]:
                parent[y_parent] = x_parent

            elif rank[x_parent] < rank[y_parent]:
                parent[x_parent] = y_parent

            else:
                parent[x_parent] = y_parent
                rank[y_parent] += 1

        for a, b in pairs:
            union(a, b)

        mp = {}

        for i in range(n):
            root = find(i)
            if root not in mp:
                mp[root] = []
            mp[root].append(i)

        s = list(s)

        for indices in mp.values():
            chars = sorted(s[i] for i in indices)

            for k, idx in enumerate(indices):
                s[idx] = chars[k]

        return ''.join(s)
        