#Given a string s, the task is to change the complete string to uppercase or lowercase depending on the case of the first character.

def modify(self, s: str) -> str:
    if s[0].isupper():
        return s.upper()
    else:
        return s.lower()