from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = dict(Counter(nums))
        return sorted(d, key= lambda x : d[x], reverse=True)[:k]