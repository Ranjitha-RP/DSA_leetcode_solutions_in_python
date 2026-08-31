class Solution(object):
    def subsetsWithDup(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        ans=[]
        nums.sort()
        def solve(i,curr):
            if i==len(nums):
                ans.append(curr[:])
                return
        
            curr.append(nums[i])
            solve(i+1,curr)

            curr.pop()
            i+=1
            while i<len(nums) and nums[i]==nums[i-1]:
                i+=1
            solve(i,curr)

        solve(0,[])
        return ans
    



        


        