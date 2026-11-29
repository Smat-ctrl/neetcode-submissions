class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        s1 = ""
        s2 = ""

        for i in range(len(s)):
            if s[i].isalnum():
                s1 += s[i]
        
        for i in range(len(s1) - 1, -1, -1):
            s2 += s1[i]

        return s2 == s1
 