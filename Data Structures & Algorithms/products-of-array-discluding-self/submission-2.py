import math
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res=[]
        prod=math.prod(nums)
        
        for i,element in enumerate(nums) :
            if (element ==0) :
                pop=nums.pop(i)
                prodzero=math.prod(nums)
                res.append(prodzero)
                nums.insert(i,element)
            else :
                res.append(prod//element)

        return res