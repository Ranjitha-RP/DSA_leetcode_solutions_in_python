class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        map={}
        stack=[]
        for i in range(len(nums2)-1,-1,-1):
            while stack and stack[-1]<=nums2[i]:
                stack.pop()
            if stack:
                map[nums2[i]]=stack[-1]
            else:
                map[nums2[i]]=-1
            stack.append(nums2[i])
        ans=[]
        for x in nums1:
            ans.append(map[x])
        return ans


        