class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        nums.sort(reverse=True)
        for i in range(len(nums)):
            if i+1==k:
                return nums[i]