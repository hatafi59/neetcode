class Solution:

    def encode(self, strs: List[str]) -> str:
        n,s ="",""
        for it in strs:
            n+=str(len(it))+"."
            s+=it
        return n+s[::-1]
    # 5.5.dlroWolleH    > 0-->13
    def decode(self, s: str) -> List[str]:
        i,j = 0,len(s)-1
        l = 0
        result = []
        while i<j :
            while s[i]!='.':
                i+=1
            length = int(s[l:i])
            i+=1
            l=i
            result.append(s[j-length+1:j+1][::-1])
            j-=length
        return result
