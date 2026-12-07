class Solution(object):
    def containsNearbyDuplicate(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: bool
        """
        seen={}
        for i in range(len(nums)):
            if nums[i] not in seen:
                seen[nums[i]]=i
            else:
                if abs(seen[nums[i]]-i) <= k:
                    return True
                seen[nums[i]]=i
        return False      
            
            
            
