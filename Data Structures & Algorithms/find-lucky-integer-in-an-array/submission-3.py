class Solution:
    def findLucky(self, arr: List[int]) -> int:
        m = Counter(arr)
        ans = -1
        for k,v in m.items():
            if k == v and k > ans:
                ans = k
        return ans 