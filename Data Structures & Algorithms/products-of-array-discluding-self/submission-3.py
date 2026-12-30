class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod , count_zero = 1,0

        output = []
        for num in nums:
            if num:
                prod *= num
            
            else:
                count_zero +=1
        
        if count_zero > 1:
            return ([0] * len(nums))


        output = ([0] * len(nums))

        for i,num in enumerate(nums):
            if count_zero:
                output[i] = 0 if num else prod
            else:
                output[i] = prod // num
        
        return output



