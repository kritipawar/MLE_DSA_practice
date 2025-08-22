"""

Given a string s, find the length of the longest substring without duplicate characters.

 

Example 1:

Input: s = "abcabcbb"
Output: 3
Explanation: The answer is "abc", with the length of 3.
Example 2:

Input: s = "bbbbb"
Output: 1
Explanation: The answer is "b", with the length of 1.
Example 3:

Input: s = "pwwkew"
Output: 3
Explanation: The answer is "wke", with the length of 3.
Notice that the answer must be a substring, "pwke" is a subsequence and not a substring.
 



"""



class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        position_dict = {}
        max_length = 0
        left = 0
    
        for ind, char in enumerate(s):
            if char in position_dict and position_dict[char]>=left:
                left = position_dict[char]+1
           
            position_dict[char] = ind
            max_length = max(max_length, ind-left+1)
        return max_length
                



        