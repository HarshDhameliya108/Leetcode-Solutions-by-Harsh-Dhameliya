
class Solution:
    def generateParenthesis(self, n: int) -> list[str]:

        result = []
        stack = []

        def backtrack(openN, closeN):

            # Base condition
            if openN == closeN == n:
                result.append("".join(stack))
                return

            # Add opening bracket
            if openN < n:
                stack.append("(")
                backtrack(openN + 1, closeN)
                stack.pop()

            # Add closing bracket
            if closeN < openN:
                stack.append(")")
                backtrack(openN, closeN + 1)
                stack.pop()

        backtrack(0, 0)

        return result
