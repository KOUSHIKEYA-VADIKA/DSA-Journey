class Solution(object):
    def maxScore(self, cardPoints, k):
        """
        :type cardPoints: List[int]
        :type k: int
        :rtype: int
        """
        leftsum,rightsum,maxsum=0,0,0
        for i in range(k):
            leftsum+=cardPoints[i]
        maxsum=leftsum
        index=len(cardPoints)-1
        for i in range(k-1,-1,-1):
            leftsum-=cardPoints[i]
            rightsum+=cardPoints[index]
            index=index-1
            maxsum=max(maxsum,leftsum+rightsum)
        return maxsum