#Given an array arr[] containing strings of names. Your task is to return the longest 
#string. If there are multiple names of the longest size, return the first occurring name.
class Solution:
    def longest(self, arr):
        longest_name = arr[0]
        for name in arr:
            if len(name) > len(longest_name):
                longest_name = name     

            return longest_name