#Given two strings s1 and s2, merge them alternatively i.e. the first character of s1 then the first 
# character of s2 and so on till the strings end.

def merge_alt(self,s1,s2):
    result = ""
    n = max(len(s1), len(s2))

    for i in range(n):
         if i < len(s1):
            result += s1[i]
         if i < len(s2):
            result += s2[i]

    return result        
