class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        """
        :type ransomNote: str
        :type magazine: str
        :rtype: bool
        """

        for ch in ransomNote:
            if ransomNote.count(ch) >magazine.count(ch):
                return False
        return True


        