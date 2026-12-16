#Given a number n, remove consecutive repeated digits from it.

#Examples:

#Input: n = 1224
#Output: 124

def modify(self, N):
    s = str(N)
    result = ""
    for i in range(len(s)):
        if i == 0 or s[i] != s[i - 1]:
            result += s[i]
    return result