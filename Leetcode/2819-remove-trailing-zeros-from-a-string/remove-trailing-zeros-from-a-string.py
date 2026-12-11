class Solution:
    def removeTrailingZeros(self, num: str) -> str:
        return num.rstrip('0')
        # index=0
        # for i in range(len(num)-1,0,-1):
        #     if int(num[i])>0:
        #         index=i
        #         break
        # if len(num)<=1:return num
        # else :
        #     s=num[:index+1]
        #     return s
            
        