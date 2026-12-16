#Given a binary string s. Return the length of the longest substring containing only ‘1’.

#Examples:

#Input: s = "110"
#Output: 2

def longestSubstring(self, s: str) -> int:
    count = 0
    max_count = 0
    for char in s:
        if char == '1':
            count += 1
            max_count = max(max_count, count)
        else:
            count = 0
    return max_count