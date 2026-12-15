#Given a string s consisting only of English alphabets, check whether it is a palindrome 
# or not, ignoring the case of the letters. A string is a palindrome if it reads the same
#  forward and backward when case differences are ignored.
#Return true if s is a palindrome, otherwise return false.

def is_palindrome(s):
    s = s.lower()

    left = 0
    right = len(s) - 1

    while left<right:
        if s[left] != s[right]:
            return False

    return True