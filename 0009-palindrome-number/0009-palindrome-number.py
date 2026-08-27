class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        # num=str(x)
        # list_num=list(num)
        # list_num.reverse()
        # joined_list="".join(list_num)
        # if num==joined_list:
        #     return True
        # return False


        num=str(x)
        if str(x)==num[::-1]:
            return True
        return False



        

    

