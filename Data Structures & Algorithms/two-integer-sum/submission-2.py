class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        memo = {}

        for i,num in enumerate(nums):

            val = target - num

            if val in memo:
                return [memo[val],i]
            
            else:
                memo[num] = i
            
        return 