class Solution(object):
    def sortedSquares(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        # squared=[]
        # for i in nums:
        #     squared.append(i*i)
        # return sorted(squared,reverse=False) 
        for i in range(len(nums)):
            nums[i]=nums[i]*nums[i]
        return sorted(nums,reverse=False)



        