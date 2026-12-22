class Solution(object):
    def maxDepth(self, s):
        stack = []
        k = 0
        for char in s:
            if char == '(':
                stack.append(char)
                k = max(k,len(stack))
            elif char == ')':
                stack.pop()
        return k