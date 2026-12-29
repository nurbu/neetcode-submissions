class Solution:
    def maxProductDifference(self, nums: List[int]) -> int:
        nums.sort()
        w,x = nums[0],nums[1]
        y,z = nums[-2], nums[-1]
        ans = (z*y) - (x*w)
        return ans