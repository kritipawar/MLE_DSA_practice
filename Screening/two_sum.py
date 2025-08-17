class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ref_dict = {}
        for i, k in enumerate(nums):
            if target-k in ref_dict:
                return [i, ref_dict[target-k]]
            else:
                ref_dict[k]=i