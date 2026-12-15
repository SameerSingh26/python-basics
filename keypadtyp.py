#Given a string s consisting of lowercase English letters. Each letter corresponds to a number on a standard keypad, as shown in the figure.
#Replace every character in s with its corresponding keypad number and return the resulting numeric string.

#Examples:Input: s = "geeksforgeeks"Output: 4335736743357

def keypad_typing(s: str) -> str:
    keypad = ["abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"]
    result = ""
    for char in s:
        for i in range(len(keypad)):
            if char in keypad[i]:
                result += str(i + 2)
                break
    return result