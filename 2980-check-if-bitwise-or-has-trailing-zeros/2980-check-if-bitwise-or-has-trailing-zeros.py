class Solution:
    def hasTrailingZeros(self, nums: List[int]) -> bool:
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                a=nums[i]|nums[j]
                b=bin(a)[2:]
                if b[-1]=='0':
                    return True
                    break
        else:
            return False