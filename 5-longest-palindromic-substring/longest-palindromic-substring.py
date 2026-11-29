class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        ans = ""
        for i in range(n):
            st = end = i
            while st >= 0 and end < n and s[st] == s[end]:
                st -= 1
                end += 1
            temp = s[st + 1 : end]
            if len(temp) > len(ans):
                ans = temp
            st,end = i,i + 1
            while st >= 0 and end < n and s[st] == s[end]:
                st -= 1
                end += 1
            temp = s[st + 1 : end]
            if len(temp) > len(ans):
                ans = temp
        return ans
        