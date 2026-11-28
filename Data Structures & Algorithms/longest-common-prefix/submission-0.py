class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        hashmap = defaultdict(int)

        for i in range(len(strs)):
            value = strs[i]
            chars = ""
            for c in value:
                chars += c
                if chars in hashmap:
                    hashmap[chars] += 1
                else:
                    hashmap[chars] = 1
        

        maxPrefix = ""
        for item in hashmap:
            if len(item) > len(maxPrefix) and hashmap[item] == len(strs):
                maxPrefix = item

        return maxPrefix