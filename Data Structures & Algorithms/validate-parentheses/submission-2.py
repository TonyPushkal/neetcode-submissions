class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for bracket in s:
            if bracket == "(":
                stack.append(")")
            elif bracket == "[":
                stack.append("]")
            elif bracket == "{":
                stack.append("}")
            else:
                if len(stack) == 0:
                    return False
                expected = stack.pop()
                if bracket != expected:
                    return False
        return len(stack) == 0 