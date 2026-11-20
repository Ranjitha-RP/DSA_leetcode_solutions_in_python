class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        lis=[]
        count=0
        for i in nums:
            if i==1:
                count+=1
            else:
                lis.append(count)
                count=0
        lis.append(count)
        return max(lis)
        