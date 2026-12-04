class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        d = set(nums)
        mx = 0

        while d:
            l = min(d)
            t = 0

            while l in d:
                d.remove(l)
                t += 1
                l += 1

            mx = max(mx, t)

        return mx

        