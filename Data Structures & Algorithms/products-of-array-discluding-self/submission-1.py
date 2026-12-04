class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # [-1 , 0 , 1 , 2 , 3 ] -->
            # [-1 , 0 , 0 , 0 , 0 ]
            # [ 0 , 0 , 6 , 6 , 3]
        # [-1 , 0 , 1 , 2 , 3 ]  <--
        n=len(nums)
        left = nums[::]
        right= nums[::]

        for i in range(1,n):
            left[i]*=left[i-1]
            right[n-1-i]*=right[n-i]

        r= [0]*n
        r[0],r[-1]=right[1],left[-2]

        for i in range(1,n-1):
            r[i]= left[i-1]*right[i+1]

        return r
            
        