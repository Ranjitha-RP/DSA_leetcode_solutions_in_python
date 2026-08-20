class Solution(object):
    def searchMatrix(self, matrix, target):
        """
        :type matrix: List[List[int]]
        :type target: int
        :rtype: bool
        """
        m=len(matrix)
        n=len(matrix[0])
        row=0
        col=n-1
        while col>=0 and row<m:
            if target==matrix[row][col]:
                return True
            elif target <matrix[row][col]:
                col-=1
            else:
                row+=1
        return False



        