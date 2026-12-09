class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left=0
        add=0
        minlength=float('inf')
        for right in range(len(nums)):
            add+=nums[right]
            while(add>=target):
                minlength=min(right-left+1,minlength)
                add-=nums[left]
                left+=1
        if minlength==float('inf'):
            return 0
        else:
            return minlength

