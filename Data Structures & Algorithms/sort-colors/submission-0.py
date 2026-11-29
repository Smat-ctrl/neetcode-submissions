class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        temp = []
        hashmap = defaultdict(int)

        for num in nums:
            if num in hashmap:
                hashmap[num] += 1
            else:
                hashmap[num] = 1
        
        for i in range(0, 3, 1):
            if i in hashmap:
                for j in range(hashmap[i]):
                    temp.append(i)
        
        nums[:] = temp