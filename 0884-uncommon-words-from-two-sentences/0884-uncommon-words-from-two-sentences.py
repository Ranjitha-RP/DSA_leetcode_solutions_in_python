class Solution(object):
    def uncommonFromSentences(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: List[str]
        """

        words=(s1+" "+s2).split()
        word_counts=Counter(words)
        return [word for word,count in word_counts.items() if count==1 ]

