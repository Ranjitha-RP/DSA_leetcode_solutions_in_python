class Solution(object):
    def reverseWords(self, s):
        """
        :type s: str
        :rtype: str
        """
        sp=[]
        splitted_s=s.split()
        for i in splitted_s:
            sp.append(i[::-1])
            
        return " ".join(sp)
        

        