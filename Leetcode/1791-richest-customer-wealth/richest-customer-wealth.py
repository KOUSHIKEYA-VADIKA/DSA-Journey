class Solution(object):
    def maximumWealth(self, accounts):
        """
        :type accounts: List[List[int]]
        :rtype: int
        """
        wealth=0
        for j in accounts:
            m=sum(j)
            wealth=max(wealth,m)
        return wealth
           

            