class Solution(object):
    def simplifyPath(self, path):
        stack = []
        for s in path.split('/'):
            if s == '..':
                if stack:
                    stack.pop()
            elif s == '.' or s == '':
                continue
            else:
                stack.append(s)
        return '/'+'/'.join(stack)