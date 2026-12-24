class Solution(object):
    def minAddToMakeValid(self, s):
        stack = []
        k = 0
        for char in s:
            if char == '(':
                stack.append(char)
            elif len(stack)!=0:
                stack.pop()
            else:
                k += 1
        return len(stack)+k