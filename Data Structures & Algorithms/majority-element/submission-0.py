class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        hashmap = defaultdict(int)
        majorityCondition = len(nums) // 2

        for i in range(len(nums)):
            val = nums[i]
            if val in hashmap:
                hashmap[val] += 1
            else:
                hashmap[val] = 1
        
        for item in hashmap:
            if hashmap[item] > majorityCondition:
                return item
                