class Solution(object):
    def relativeSortArray(self, arr1, arr2):
        """
        :type arr1: List[int]
        :type arr2: List[int]
        :rtype: List[int]
        """
        counts=Counter(arr1)
        res=[]
        for num in arr2:
            if num in counts:
                res.extend([num]*counts[num])
                del counts[num]
        remaining=[]
        for num,count in counts.items():
            remaining.extend([num]*count)
        remaining.sort()
        res.extend(remaining)
        return res

        