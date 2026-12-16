#Given a string s of length n, made up of only uppercase characters 'R' and 'G', where 'R' stands for Red and 'G' stands for Green. Find the minimum number of characters need to be changed so that the entire string becomes of the same colour.

#Examples:Input: s = "RGRGR" Output: 2

def redOrgreen(self, s):
    countR = s.count('R')
    countG = s.count('G')
    return min(countR, countG)