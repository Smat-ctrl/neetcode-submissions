class Solution:
    def trap(self, height: List[int]) -> int:
        i = 0
        j = i + 1
        temp_count = 0
        total = 0
        while j < len(height):
            if height[i] == 0:
                i += 1
                j += 1
                continue
            
            if height[i] > height[j]:
                temp_count += (height[i] - height[j])
                j += 1
                continue
            
            if height[i] <= height[j]:
                total += temp_count
                temp_count = 0
                i = j
                j += 1
        
        j = len(height) - 1
        k = j - 1
        temp_count = 0

        while k > i:
            if height[j] > height[k]:
                temp_count += height[j] - height[k]
                k -= 1
            else:
                total += temp_count
                temp_count = 0
                j = k
                k -= 1
        total += temp_count
        return total


            