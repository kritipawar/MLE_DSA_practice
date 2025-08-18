"""

Given an integer array nums and an integer k, return the k most frequent elements. You may return the answer in any order.

 

Example 1:

Input: nums = [1,1,1,2,2,3], k = 2
Output: [1,2]
Example 2:

Input: nums = [1], k = 1
Output: [1]
 

Constraints:

1 <= nums.length <= 105
-104 <= nums[i] <= 104
k is in the range [1, the number of unique elements in the array].
It is guaranteed that the answer is unique.


"""

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for i in nums:
            if i in freq:
                freq[i]+=1
            else:
                freq[i]=1
        return [k for k, v in sorted(freq.items(), key=lambda x: x[1], reverse=True)][:k]


"""     1
      /   \
     3     9
    / \
   5   7 


Example Walkthrough
nums = [1,1,1,2,2,3], k = 2

Frequencies = {1: 3, 2: 2, 3: 1}

Heap process:

Push (3,1) → heap = [(3,1)]

Push (2,2) → heap = [(2,2), (3,1)]

Push (1,3) → heap grows > k, pop → [(2,2), (3,1)]

Final heap = [(2,2), (3,1)] → top 2 frequent = [2,1].

"""


## Solution with min heap 

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = Counter(nums)
        heap = []

        for num, count in freq.items():
            heapq.heappush(heap, (count, num))
            if len(heap) > k:
                heapq.heappop(heap)  # remove least frequent
        
        return [num for count, num in heap]

"""
Space Complexity O(n)
Time Complexity O(n log k)
"""


        