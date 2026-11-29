class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for c in s:
            if c == '(' or c == "{" or c == "[":
                stack.append(c)
            if c == '}' or c == ']' or c == ")":
                if not stack:
                    return False
                bracket = stack.pop()

                if c == '}' and not bracket == '{':
                    return False
                
                if c == ']' and not bracket == '[':
                    return False
                
                if c == ')' and not bracket == '(':
                    return False
            
        return True if not stack else False
