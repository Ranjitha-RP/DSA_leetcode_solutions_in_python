class Solution(object):
    def subtractProductAndSum(self, n):
        """
        :type n: int
        :rtype: int
        """
        
        digits=[int(ch) for ch in str(n)]
        
        product=1
        total_sum=0
        for d in digits:
           product=product*d
           total_sum+=d
        return product-total_sum



        
        