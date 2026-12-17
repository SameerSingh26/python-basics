#Given an odd number in the form of string, the task is to make largest even number possible from the given number provided one is allowed to do exactly only one swap operation, if no such number is possible then return the input string itself.

#ExamplesInput: s = 4543 ,Output: 4534

def makeEven(self, s):
    num = list(s)
    last =num[-1]

    for i in range(len(num) - 2):
        if num[i] in "02468" and num[i]>last:
            num[i],num[-1] = num[-1], num[i]
            return "".join(num)

    for i in range(len(num) - 2, -1, -1):
        if num[i] in "02468" and num[i]<last:
            num[i],num[-1] = num[-1], num[i]
            return "".join(num)

    return s