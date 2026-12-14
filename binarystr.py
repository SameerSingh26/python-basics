#Given a non-empty sequence of characters s, return true if sequence is Binary, else false.

def isBinary(self, s):
    for ch in s:
        if ch != '0' and ch != '1':
            return False

        return True