class Solution(object):
    def findDisappearedNumbers(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        # result=[]
        # for num in range(1,len(nums)+1):
        #     if num not in nums:
        #         result.append(num)
        # return result

        result=[]
        for num in nums:
            index=abs(num)-1

            if nums[index]>0:
                nums[index]=-nums[index]
        for i in range(len(nums)):
            if nums[i]>0:
                result.append(i+1)
        return result



    
            
        