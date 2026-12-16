#Given a number in form of a string s. Check whether it is divisible by 4 or not.
#Examples :
#Input: s = "1124"
#Output: true

def isDivisibleBy4(self, s: str) -> bool:
    if len(s) < 2:
        return int(s) % 4 == 0
    last_two = int(s[-2:])
    return last_two % 4 == 0