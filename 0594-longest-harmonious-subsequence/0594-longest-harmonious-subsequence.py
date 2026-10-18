class Solution(object):
    def findLHS(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        freq={}
        for n in nums:
            freq[n]=freq.get(n,0)+1
        longest=0
        for n in freq:
            if n+1 in freq :
                length=freq[n]+freq[n+1]
                longest=max(length,longest)
        return longest
        