#Given two strings s1 and s2, join s1 and s2 into one string, reverse it, and return the reversed string.

def concatReverse(self, s1: str, s2: str) -> str:
   result = s1 + s2
   reversed_string = result[::-1]
   return reversed_string