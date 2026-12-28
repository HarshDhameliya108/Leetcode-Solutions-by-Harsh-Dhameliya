
class Solution:
    def isValid(self, s: str) -> bool:

        # My approach which is complex

        # stack = []

        # for i in range(len(s)):

        #     if s[i] == '(' or s[i] == '[' or s[i] == '{':
        #         stack.append(s[i])

        #     elif s[i] == ')':
        #         if not stack or stack[-1] != '(':
        #             return False
        #         stack.pop()

        #     elif s[i] == ']':
        #         if not stack or stack[-1] != '[':
        #             return False
        #         stack.pop()

        #     elif s[i] == '}':
        #         if not stack or stack[-1] != '{':
        #             return False
        #         stack.pop()

        # return len(stack) == 0

        # optimal Approach

        #TC - n, sc -n

        stack = []

        closeToOpen = {')':'(','}':'{',']':'[',}

        for c in s:
            if c in closeToOpen:
                if stack and stack[-1] == closeToOpen[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
            
        return True if not stack else False
