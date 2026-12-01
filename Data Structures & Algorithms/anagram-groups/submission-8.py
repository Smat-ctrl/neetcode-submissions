class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mp = defaultdict(int)
        res = []
        idx = 0

        for i in range(len(strs)):
            val = tuple(sorted(strs[i]))
            if val in mp:
                res[mp[val]].append(strs[i])
            else:
                mp[val] = idx
                idx += 1
                res.append([strs[i]])
        return res
