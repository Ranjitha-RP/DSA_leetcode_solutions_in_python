class Solution(object):
    def sortedSquares(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        squared=[]
        for i in nums:
            squared.append(i*i)
        return sorted(squared,reverse=False) 


        