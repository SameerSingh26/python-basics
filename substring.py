#Given a binary string s, count the number of substrings that start and end with 1.

def binarysubstring(self, s):
    count = 0
    n = len(s)
    for i in range(n):
        if s[i] == '1':
            for j in range(i, n):
                if s[j] == '1':
                    count += 1
    return count

