class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = {}

        for it in strs:
            key = "".join(sorted(it))

            if key not in d:
                d[key] = []

            d[key].append(it)

        return list(d.values())