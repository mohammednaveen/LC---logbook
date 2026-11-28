class Solution:
    def reverseWords(self, s: str) -> str:
        s = s+' '
        word, res = '',''
        for i in s:
            if i ==' ':
                word = word[::-1]
                res = res + word + ' '
                word = ''
            else:
                word = word + i
        res = res[:-1]
        return res