from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = Counter(nums)
        return sorted(d, key=lambda x: d[x], reverse=True)[:k]

    # sorted(d)           # [1, 2, 3]
    # sorted(d.keys())    # [1, 2, 3]
    # sorted(d.values())  # [5, 6, 7]
    # sorted(d.items())   # [(1, 5), (2, 6), (3, 7)]