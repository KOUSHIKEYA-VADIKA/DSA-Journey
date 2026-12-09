class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left=0
        l=[]
        max_length=0
        for right in range(len(s)):
            while s[right] in l:
                l.remove(s[left])
                left+=1
            l.append(s[right])
            length=right-left+1
            max_length=max(max_length,length)
        return max_length


            
        