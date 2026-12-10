class Solution:
    def maxArea(self, height: list[int]) -> int:
        right=len(height)-1
        left=0
        maxwidth=0
        maxarea=0
        while(left<right):
            area=min(height[left],height[right])*(right-left)
            maxarea=max(area,maxarea)
            if height[left]<height[right]:
                left+=1
            else:
                right-=1
        return maxarea

            


           



        