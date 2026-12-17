class Solution(object):
    def reversePrefix(self, word, ch):

        """
        :type word: str
        :type ch: str
        :rtype: str
        """
        stack=[]
        index=word.find(ch)
        for i in range(index,-1,-1):
            stack.append(word[i])
        for i in range(index+1,len(word)):
            stack.append(word[i])
        return "".join(stack)


        