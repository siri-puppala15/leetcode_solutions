class Solution(object):
    def asteroidCollision(self, asteroids):
        stack = []
        for s in asteroids:
            while stack and s<0 and stack[-1]>0:
                if stack[-1] < abs(s):
                    stack.pop()
                elif stack[-1]==abs(s):
                    stack.pop()
                    s = 0
                    break
                else:
                    s=0
                    break
            if s!=0:
                stack.append(s)
        return stack