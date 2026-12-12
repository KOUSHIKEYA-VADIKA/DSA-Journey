class Solution:
    def strongPasswordCheckerII(self, password: str) -> bool:
        symbols="!@#$%^&*()-+"
        lcase=False
        ucase=False
        digit=False
        special_ch=False
        if len(password)<8:
            return False
        for i in range(len(password)):
            if password[i].islower():
                lcase=True
            if password[i].isupper():
                ucase=True
            if password[i].isdigit():
                digit=True
            if password[i] in symbols:
                special_ch=True
            if i+1<len(password) and password[i]==password[i+1]:
                return False
        return lcase and ucase and digit and special_ch
