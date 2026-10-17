class Solution(object):
    def searchRange(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """

        #        time complexity of O(n)
        # target_fix=[-1,-1]
        # n=len(nums)
        # for i in range(len(nums)-1):
        #     if nums[i]==target:
        #         if target_fix[0]==-1:
        #             target_fix[0]=i
        #         target_fix[1]=i
            
        # return target_fix

        def findFirst():
            left,right = 0,len(nums)-1
            result=-1

            while left<=right:
                mid=(left+right)//2
                if nums[mid]==target:
                    result=mid
                    right=mid-1
                elif nums[mid]>target:
                    right=mid-1
                else:
                    left=mid+1
            return result
        def findLast():
            left,right=0,len(nums)-1
            result=-1
            while left<=right:
                mid=(left+right)//2

                if nums[mid]==target:
                    result=mid
                    left=mid+1
                elif nums[mid]>target:
                    right=mid-1
                else:
                    left=mid+1
            return result
        return [findFirst(),findLast()]




            



        