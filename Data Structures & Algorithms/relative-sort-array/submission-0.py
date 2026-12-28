class Solution:
    def relativeSortArray(self, arr1: List[int], arr2: List[int]) -> List[int]:
        nums = Counter(arr1)
        ans = []
        for i in arr2:
            for j in range(nums.pop(i)):
                ans.append(i)
        new_dict = dict(sorted(nums.items()))
        for i in new_dict:
            for j in range(new_dict[i]):
                ans.append(i)
        return ans