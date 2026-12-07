class Solution:
    def isPalindrome(self, s: str) -> bool:
        t=''
        for i in s:
            if i.isalnum():
                t+=i.lower()
        # print(t , t[::-1])

            
        return t == t[::-1]