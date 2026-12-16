def ispal(s):
    if s==s[::-1]:
        return True
    return False
def valid_palindrome(s):
    # s: a string of lowercase letters
    # return True or False
    if ispal(s):
        return True
    for i in range(len(s)-1):
        if ispal(s[:i]+s[i+1:]):
            return True
    return False

    pass