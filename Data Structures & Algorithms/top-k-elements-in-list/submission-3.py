class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_count = {}

        for num in nums:
            num_count[num] = num_count.setdefault(num,0) +1
        
        output = dict(sorted(num_count.items(), key = lambda x : x[1] , reverse = True))

        return list(output.keys())[:k]
