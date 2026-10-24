class Solution(object):
    def nextGreatestLetter(self, letters, target):
        """
        :type letters: List[str]
        :type target: str
        :rtype: str
        """
        st,end=0,len(letters)-1
        while st<=end:
            mid=st+(end-st)//2
            if letters[mid]>target:
                end=mid-1
            else:
                st=mid+1
        return letters[st % len(letters)]

        