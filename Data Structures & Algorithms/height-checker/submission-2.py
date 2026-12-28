class Solution:
    def heightChecker(self, heights: List[int]) -> int:
        nums = sorted(heights)
        ans = 0
        for i,j in zip(nums,heights):
            if i != j:
                ans += 1
        return ans