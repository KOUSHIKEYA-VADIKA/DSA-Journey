class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        start=0
        end=len(nums)-1
        middle=0

        while middle <= end:
            val=nums[middle]
            match val:
                case 0:
                    nums[middle],nums[start]=nums[start],nums[middle]
                    start+=1
                    middle+=1
                case 1:
                    middle+=1
                case 2:
                    nums[middle],nums[end]=nums[end],nums[middle]
                    end-=1






            
            
                

                


         





        