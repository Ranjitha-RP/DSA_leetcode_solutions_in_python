class Solution(object):
    def solveNQueens(self, n):
        """
        :type n: int
        :rtype: List[List[str]]
        """
        ans=[]
        board=[['.' for _ in range(n)] for _ in range(n)] 

        def issafe(board,row,col,n):
            #check same column
            for i in range(row):
                if board[i][col]=='Q':
                    return False

            #check upper left diagonal
            i=row-1
            j=col-1

            while i>=0 and j>=0:
                if board[i][j]=='Q':
                    return False
                i-=1
                j-=1

            #check upper right diagonal
            i=row-1
            j=col+1

            while i>=0 and j<n:
                if board[i][j]=='Q':
                    return False
                i-=1
                j+=1
            return True

        def Nqueens(board,row,n,ans):
            #all queen placed
            if row==n :
                ans.append([''.join(r) for r in board])
                return
            
            #try every column in this row
            for col in range(n):
                if issafe(board,row,col,n):
                    board[row][col]='Q'
                    Nqueens(board,row+1,n,ans)

                    #backtrack
                    board[row][col]='.'
        Nqueens(board,0,n,ans)
        return ans

      
        



        