class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = 1
        arr1 = [1] * len(nums)
        arr2 = [1] * len(nums)
        res = [1] * len(nums)

        for i in range(len(nums)):
            arr1[i] = prefix
            prefix *= nums[i]

        postfix = 1
        for j in range(len(nums) - 1, -1, -1):
            arr2[j] = postfix
            postfix *= nums[j]
        
        for i in range(len(nums)):
            res[i] = arr1[i] * arr2[i]
        
        return res

