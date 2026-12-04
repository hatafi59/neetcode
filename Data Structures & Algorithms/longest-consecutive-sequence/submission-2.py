class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        d = set(nums)
        mx = 0

        for x in d:
            if x - 1 not in d:
                t = 1

                while x + t in d:
                    t += 1

                mx = max(mx, t)

        return mx