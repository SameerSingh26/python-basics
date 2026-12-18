#A football match event log is represented by a string s consisting of characters '0', '1', and '2'.
# '2' represents a penalty awarded.
# '1' represents a successful penalty conversion.
# '0' represents an unsuccessful penalty conversion.
# A successful penalty conversion occurs when a penalty award is immediately followed by a successful conversion, i.e. the substring "21" appears in the log. Count the total number of successful penalty conversions in the string.

#Examples: Input: s = "1012012112110" Output: 2,

def countSuccessfulConversions(self, s):
    count = 0
    for i in range(len(s) - 1):
        if s[i] == '2' and s[i + 1] == '1':
            count += 1
    return count