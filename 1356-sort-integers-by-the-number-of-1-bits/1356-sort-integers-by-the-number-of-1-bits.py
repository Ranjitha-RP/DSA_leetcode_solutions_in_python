class Solution(object):
    def countBits(self,x):
        return (bin(x).count('1'),x)
    def sortByBits(self, arr):
        """
        :type arr: List[int]
        :rtype: List[int]
        """
        arr.sort(key=self.countBits)
        return arr
        