'''
- You are given an integer array asteroids were asteroids[i], i is poistion of asteroid in space
- the value represents its size, negative = left, positive = right
- each asteroid moves at the same speed

collision conditions
if two asteroids meet the smaller one will explode, pop smaller
if same size pop both 
- same sign = never meet

--
approach

example = [-2,4,2,-1,3,-2,-10]

stack[-2,4,2,3,-2,-10]

stack [-2,4,2,3,-2,]
nums = 1

for i in range(1,len(nums)):
    if stack[-1] > 0:
        while nums[i]*-1 > stack[-1] and stack[-1]>0:
            stack.pop()

        if stack[-1]> 0 and stack[-1] == nums[i]*-1:
            stack.pop()
        elif stack[-1] > nums[i]*-1:
            break
    else:
        stack.append(nums[i])

return stack
    

        
        



'''



class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        for a in asteroids:
            alive = True
            while alive and a < 0 and stack and stack[-1] > 0:
                if stack[-1] < -a:
                    stack.pop()        
                elif stack[-1] == -a:
                    stack.pop()        
                    alive = False
                else:
                    alive = False     
            if alive:
                stack.append(a)
        return stack
        