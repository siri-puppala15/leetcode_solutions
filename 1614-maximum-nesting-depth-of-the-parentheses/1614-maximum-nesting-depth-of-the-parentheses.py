class Solution(object):
    def maxDepth(self, s):
        p = 0
        k = 0
        for char in s:
            if char == '(':
                p += 1
                k = max(k,p)
            elif char == ')':
                p -= 1
        return k