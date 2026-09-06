class Solution(object):
    def checkValidGrid(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: bool
        """
        n=len(grid)
        def is_valid (r,c,exp_val):
            if r<0 or c<0 or r>=n or c>=n:
                return False

            if grid[r][c]!=exp_val:
                return False

            if exp_val ==n*n-1:
                return True

            moves = [
                (-2, 1),
                (-1, 2),
                (1, 2),
                (2, 1),
                (2, -1),
                (1, -2),
                (-1, -2),
                (-2, -1)
            ]
            for dr,dc in moves:
                if is_valid(r+dr,c+dc,exp_val+1):
                    return True
            return False

        return  is_valid(0,0,0)
