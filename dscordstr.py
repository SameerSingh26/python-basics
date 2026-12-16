#Given a string s containing only lowercase alphabets, the task is to sort it in lexicographically descending order.
#Examples:
#Input: s = "geeks"
#Output: "skgee"

def reverseSort(self, s: str) -> str:
    return ''.join(sorted(s, reverse=True))