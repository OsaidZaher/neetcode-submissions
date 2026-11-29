'''
- given an integer array nums and integer value
- remove all occurences of value in nums in place
- you can manipulate the array to remove the elements 
- you need to return the count of elements not equal to value
- k = nums count not equal to value
- change the array such that teh first k elements are not value
- do not care about the remaining elements of nums or size of nums
-

--
approach 

res = []

for num in nums:
    if num == val:
        continue
    res.append(num)

nums = res[:]
return len(nums)

---



'''



class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:

        res = []
        k = 0

        for num in nums:
            if num != val:  
                res.append(num)
                k+=1

        nums[:] = res
        return k
        
        