class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        def greedy(g,s):
            n = len(g)
            m = len(s)
            l = 0
            r =0
            g.sort()
            s.sort()
            while(l<m and r<n):
                if (g[r]<=s[l]):
                    r = r+1
                l = l+1
            return r
        return greedy(g,s)
        