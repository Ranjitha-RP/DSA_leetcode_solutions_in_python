class Solution(object):
    def rotate(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        # right_part = []
        # left_part = []

        # k = k % len(nums)

        # for i in range(len(nums)):
        #     if i < len(nums) - k:
        #         left_part.append(nums[i])
        #     else:
        #         right_part.append(nums[i])

        # comp_list = right_part + left_part

        # nums[:] = comp_list
        # return nums
        k = k % len(nums)

        right_part = nums[-k:]
        left_part = nums[:-k]

        comp_list=right_part + left_part
        nums[:]=comp_list
        return nums



        