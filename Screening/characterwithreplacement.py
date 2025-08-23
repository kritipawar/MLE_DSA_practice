"""
You are given a string s and an integer k. You can choose any character of the string and change it to any other uppercase English character. You can perform this operation at most k times.

Return the length of the longest substring containing the same letter you can get after performing the above operations.

 

Example 1:

Input: s = "ABAB", k = 2
Output: 4
Explanation: Replace the two 'A's with two 'B's or vice versa.
Example 2:

Input: s = "AABABBA", k = 1
Output: 4
Explanation: Replace the one 'A' in the middle with 'B' and form "AABBBBA".
The substring "BBBB" has the longest repeating letters, which is 4.
There may exists other ways to achieve this answer too.
 

"""



class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        max_count = 0   # count of the most frequent char in window
        freq = {}
        result = 0

        for right in range(len(s)):
            freq[s[right]] = freq.get(s[right], 0) + 1
            print(freq)
            max_count = max(max_count, freq[s[right]])


            # if window size - max_count > k, shrink from left
            while (right - left + 1) - max_count > k:
                freq[s[left]] -= 1
                left += 1

            result = max(result, right - left + 1)

        return result



class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        freq = {}
        max_count = 0
        result = 0

        for right, char in enumerate(s):
            freq[s[right]] = freq.get(s[right], 0) + 1
            max_count = max(max_count, freq[s[right]])

            while (right - left + 1) - max_count > k:
                freq[s[left]]-=1
                left+=1
            
        result = max(result, right - left + 1)

        return result

                      
