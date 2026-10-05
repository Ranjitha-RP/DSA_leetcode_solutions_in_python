from collections import Counter

class Solution(object):
    def intersect(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        # Count the frequency of each number in both arrays
        c1 = Counter(nums1)
        c2 = Counter(nums2)
        
        # Take the intersection of counts (min frequency of shared elements)
        # and expand it back into a list of elements
        return list((c1 & c2).elements())
    