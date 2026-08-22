class Solution(object):
    def spiralOrder(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: List[int]
        """
        m=len(matrix)
        n=len(matrix[0])
        sr=0
        er=m-1
        ec=n-1
        sc=0
        ans=[]
        while sr<=er and sc<=ec:
            #top boundary
            for j in range(sc,ec+1):
                ans.append(matrix[sr][j])
            
            #right boundary
            for i in range(sr+1,er+1):
                ans.append(matrix[i][ec])

            #bottom line
            for j in range(ec-1,sc-1,-1):
                if sr==er:
                    break
                ans.append(matrix[er][j])

            #left boundary
            for i in range(er-1,sr,-1):
                if sc==ec:
                    break
                ans.append(matrix[i][sc])

            sr+=1
            er-=1
            sc+=1
            ec-=1             
        return ans
