#Given a string s, convert the first letter of each word in the string to uppercase.

def convert(self, s: str) -> str:
    words = s.split()
    result = []

    for word in words:
        result.append(word.capitalize())

    return " ".join(result)


def convert(self, s: str) -> str:
        # code here
        return s.title()