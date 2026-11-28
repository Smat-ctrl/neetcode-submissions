class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        temp = []
        k = 0
        for i in range(len(nums)):
            if nums[i] == val:
                continue
            else:
                temp.append(nums[i])
                k+=1
        nums[:] = temp
        return k

