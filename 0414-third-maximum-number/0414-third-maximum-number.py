class Solution(object):
    def thirdMax(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        first=second=third=-float('inf')
        for n in nums:
            if n in (first,second,third):
                continue
            if n>first:
                third=second
                second=first
                first=n
            elif n>second:
                third=second
                second=n
            elif n>third:
                third=n
        return third if third!=-float('inf') else first


        


            
        