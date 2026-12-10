class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        m = {}
        ans = []
        for i,j in enumerate(nums2):
            m[j] = i
        for i in nums1:
            cur = m[i]
            val = nums2[cur]
            for j in range(cur+1,len(nums2)):
                curnum = nums2[j]
                if curnum > val:
                    val = curnum
                    break
            if val == nums2[cur]:
                val = -1
            ans.append(val)
        return ans