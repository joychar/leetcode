class Solution:
    def longestPalindrome(self, s: str) -> str:
        #中心扩散
        res_len = 0
        res_start = 0
        for i in range(0, len(s)):
            #奇数长
            l = i
            r = i
            while(l >= 0 and  r < len(s) and s[l] == s[r]):
                if(r - l + 1 > res_len):
                    res_len = r - l + 1
                    res_start = l
                l -= 1
                r += 1
            #偶数长
            l = i
            r = i + 1
            while(l >= 0 and  r < len(s) and s[l] == s[r]):
                if(r - l + 1 > res_len):
                    res_len = r - l + 1
                    res_start = l
                l -= 1
                r += 1
        return s[res_start:res_start + res_len]