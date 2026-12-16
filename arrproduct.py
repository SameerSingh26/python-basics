#Given an array arr[] of integers, find if the product of all its elements is even or odd. Return true if the product is even else false.
#Examples:
#Input: arr[] = [2, 4, 3, 5]
#Output: Even. 

def isProductEven(self, arr: list) -> bool:
    for num in arr:
        if num % 2 == 0:
            return True
    return False