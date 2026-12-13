class Solution(object):
    def replaceDigits(self, s):
        # len(s)%2+1
        res = ""
        for digit,letter in enumerate(s):
            if letter.isalpha():
                res += letter
            else:
                ch = ord(s[digit-1]) + int(letter)
                if ch > 122:
                    ch = ch-26
                res += chr(ch)
        return res
        """
        :type s: str
        :rtype: str
        """
        # a = 97 and z = 122