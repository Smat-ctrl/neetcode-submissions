class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        if len(s) == 1:
            return False

        for c in s:
            if c == "]" or c == "}" or c == ")":
                if stack:
                    open_bracket = stack.pop()
                else:
                    return False
                if c == "]" and not open_bracket == "[":
                    return False
                if c == "}" and not open_bracket == "{":
                    return False
                if c == ")" and not open_bracket == "(":
                    return False
            else:
                stack.append(c)
        
        return True if not stack else False
