class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = []

        for idx, val in enumerate(temperatures):
            if not stack:
                stack.append(idx)
                continue
            while stack and val > temperatures[stack[-1]]:
                res_idx = stack.pop()
                res[res_idx] = idx - res_idx
            stack.append(idx)

        return res
