class Solution(object):
    def findTheDifference(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: str
        """
        # for ch in t:
        #     if t.count(ch)>s.count(ch):
        #         return ch

        count={}
        for ch in s:
            if ch in count:
                count[ch]+=1
            else:
                count[ch]=1
        for ch in t:
            if ch not in count:
                return ch
            count[ch]-=1

            if count[ch]<0:
                return ch



        