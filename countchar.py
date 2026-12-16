#Given a string s, count the total number of uppercase English letters present in it.

#Examples:Input: s = "ckjkUUYII" ,Output: 5

def countUppercase(s):
    count = 0
    for char in s:
        if char.isupper():
            count += 1
    return count