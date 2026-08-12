class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        
        arr=sorted(nums)
        freq=1
        n=len(nums)
        ans=arr[0]
        for i in range(len(arr)):
            if arr[i]==arr[i-1]:
                freq+=1
            else:
                freq=1
                ans=arr[i]
            if freq >n/2:
                return ans
        return ans

            
        