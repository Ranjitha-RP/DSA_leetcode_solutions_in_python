class Solution(object):
    def removeOccurrences(self, s, part):
        """
        :type s: str
        :type part: str
        :rtype: str
        """
        # stack=[]
        # for ch in s:
        #     stack.append(ch)

        #     if len(stack)>=len(part):
        #         if ''.join(stack[-len(part):])==part:
        #             del stack[-len(part):]
        # return ''.join(stack)

        while part in s:
            index=s.find(part)
            s=s[:index]+s[index+len(part):]
        return s




    