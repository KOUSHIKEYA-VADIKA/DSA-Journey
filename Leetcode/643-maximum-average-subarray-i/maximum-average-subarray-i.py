class Solution(object):
    def findMaxAverage(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: float
        """
        totalsum=sum(nums[:k])
        avg=totalsum/float(k)
        for i in range(k,len(nums)):
            totalsum+=nums[i]
            totalsum-=nums[i-k]
            avg=max(avg,(totalsum/float(k)))
        return avg

        
            


    
