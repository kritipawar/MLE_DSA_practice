"""

Given an array of integers nums and an integer k, return the total number of subarrays whose sum equals to k.

A subarray is a contiguous non-empty sequence of elements within an array.

 

Example 1:

Input: nums = [1,1,1], k = 2
Output: 2
Example 2:

Input: nums = [1,2,3], k = 3
Output: 2
 

"""




class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_sum = 0
        count = 0
        freq = {0:1}
        for num in nums:
            prefix_sum+=num
            if prefix_sum-k in freq:
                count+=freq[prefix_sum-k]
            freq[prefix_sum] = freq.get(prefix_sum, 0) + 1
        return count
                

"""
Space complexity : O(1)
time complexity : O(n)

"""