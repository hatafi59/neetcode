class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d ={}
        result =[]
        for it in strs :
            key =''.join(sorted(it))
            if key in d.keys() :
                d[key].append(it)
            else :
                d[key]=[]
                d[key].append(it)
        for l in d.values():
            result.append(l)
        return result

        