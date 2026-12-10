class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        k=k%len(nums)
        j=len(nums)-1
        i=len(nums)-k
        while(i<=j):
            nums[i],nums[j]=nums[j],nums[i]
            i+=1
            j-=1
        i=0
        j=len(nums)-k-1
        while(i<=j):
            nums[i],nums[j]=nums[j],nums[i]
            i+=1
            j-=1
        i=0
        j=len(nums)-1
        while(i<=j):
            nums[i],nums[j]=nums[j],nums[i]
            i+=1
            j-=1


            

            
