class Solution(object):
    def removeOuterParentheses(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack=[]
        l=[]
        for ch in s:
            if ch == '(':
                if len(stack)>0:
                    l.append(ch)
                stack.append(ch)
            else:
                stack.pop()
                if len(stack)>0:
                    l.append(ch)
        return "".join(l)


        