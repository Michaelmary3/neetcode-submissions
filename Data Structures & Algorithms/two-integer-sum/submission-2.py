class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
    
        if not nums:
            return []
        seen = {}
        for i, k in enumerate(nums):
            complement = target - k
            if complement in seen:
                return [seen[complement], i]
            else:
                seen[k] = i
        return []
            

