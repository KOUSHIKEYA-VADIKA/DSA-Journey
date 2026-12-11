class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        prefix=[1]*(len(nums))
        suffix=[1]*(len(nums))
        prefix[0]=nums[0]
        suffix[len(nums)-1]=nums[len(nums)-1]
        answer=[1]*(len(nums))

        for i in range(1,len(nums)):
            prefix[i]=prefix[i-1]*nums[i]
        for i in range(len(nums)-2,0,-1):
            suffix[i]=suffix[i+1]*nums[i]

        answer[0]=suffix[1]

        answer[len(nums)-1]=prefix[len(nums)-2]
        
        for i in range(1,len(nums)-1):
            answer[i]=prefix[i-1]*suffix[i+1]
        return answer


        


        

