class Solution:
    def findLucky(self, arr: List[int]) -> int:
        m = {}
        ans = -1
        for i in arr:
            m[i] = m.get(i,0)+1
        for i in arr:
            if i == m[i]:
                ans = i
        return ans