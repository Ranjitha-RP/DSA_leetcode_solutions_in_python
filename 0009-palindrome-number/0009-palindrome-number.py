class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        num=str(x)
        lis=list(num)
        lis.reverse()
        s="".join(lis)
        if num==s:
            return True
        return False


        

    

