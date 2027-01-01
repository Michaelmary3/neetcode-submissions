'''
input -- list of nums and an int called target
output -- list of the mode(s)
edge cases - no target --> return None

plan:
have an empty dictionary
loop through the list and build a dictionary of keys mapped to their counts, then return the key with the highest value
'''
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dict1 = {}
        for i in nums:
            if i in dict1:
                dict1[i] += 1
            else:
                dict1[i] = 1
        sorted_dict = sorted(dict1.items(), key = lambda item: item[1], reverse=True)
        return [num for num, i in sorted_dict[:k]]