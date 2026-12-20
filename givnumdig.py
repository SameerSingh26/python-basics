#Given two integers n and d. Return an array containing all the numbers between 0 to n that contain the 
# specific digit d.

#Examples:Input: n = 20, d = 5 ,Output: [5, 15]

class Solution:
    def findnumbers(self , n, d):
        result = []
        for i in range(na+1):
            if str(d) in str(i):
                result.append(i)
        return result