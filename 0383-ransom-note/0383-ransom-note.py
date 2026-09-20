class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        """
        :type ransomNote: str
        :type magazine: str
        :rtype: bool
        """

        # for ch in ransomNote:
        #     if ransomNote.count(ch) >magazine.count(ch):
        #         return False
        # return True

        count={}
        for ch in magazine:
            if ch in count:
                count[ch]+=1
            else:
                count[ch]=1
        for ch in ransomNote:
            if ch not in count or count[ch]==0:
                return False
            count[ch]-=1
        return True


        