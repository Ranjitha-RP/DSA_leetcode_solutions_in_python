class Solution(object):
    def dominantIndex(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        max_element=max(nums)
        for i in nums:
            if max_element!=i:
                if i*2>max_element:
                    return -1
        return nums.index(max_element)


        

        
        