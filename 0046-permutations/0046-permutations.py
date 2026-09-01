class Solution(object):
    def permute(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        ans=[]
        def get_perm(nums,idx,ans):
            #base case
            if idx==len(nums):
                ans.append(nums[:])
                return
            for i in range(idx,len(nums)):
                nums[idx],nums[i]=nums[i],nums[idx]
                get_perm(nums,idx+1,ans)
                #backtracking 
                nums[idx],nums[i]=nums[i],nums[idx]
        get_perm(nums,0,ans)
        return ans

        