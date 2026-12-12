class Solution:
    def sumOddLengthSubarrays(self, arr: list[int]) -> int:
        c=0
        for i in range(len(arr)+1):
            for j in range(i+1,len(arr)+1):
                print(arr[i:j])
                if len(arr[i:j])%2!=0:
                    c+=sum(arr[i:j])
        return c