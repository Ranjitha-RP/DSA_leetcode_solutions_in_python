class Solution(object):
    def lengthOfLastWord(self, s):
        """
        :type s: str
        :rtype: int
        """
        list_s=s.split()
        last_world=list_s[-1]
        return len(last_world)
        