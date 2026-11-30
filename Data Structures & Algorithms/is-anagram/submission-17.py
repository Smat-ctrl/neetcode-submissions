class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        h1 = defaultdict(int)
        h2 = defaultdict(int)

        for c in range(len(s)):
            h1[s[c]] += 1
        
        for c in range(len(t)):
            h2[t[c]] += 1
        
        for val in h1:
            if not h1[val] == h2[val]:
                return False
        
        return True