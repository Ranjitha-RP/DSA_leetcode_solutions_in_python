class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        # with sort function
        # if sorted(s)==sorted(t):
        #     return True
        # return False

        #without sort() function

        if len(s)!=len(t):
            return False
        count={}
        for ch in s:
            count[ch]=count.get(ch,0)+1
        for ch in t:
            if ch not in count:
                return False
            count[ch]-=1
        return all(x==0 for x in count.values())





        