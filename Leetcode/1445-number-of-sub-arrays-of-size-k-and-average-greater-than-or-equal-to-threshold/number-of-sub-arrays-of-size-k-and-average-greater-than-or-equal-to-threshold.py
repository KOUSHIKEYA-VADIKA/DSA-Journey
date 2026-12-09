class Solution(object):
    def numOfSubarrays(self, arr, k, threshold):
        """
        :type arr: List[int]
        :type k: int
        :type threshold: int
        :rtype: int
        """
        count,window=0,0
        window=sum(arr[:k])
        avg=window/float(k)
        if avg >= threshold:
            count += 1
        for i in range(k,len(arr)):
            window+=arr[i]
            window-=arr[i-k]
            avg=window/float(k)
            if avg>=threshold:
                count+=1
        return count


