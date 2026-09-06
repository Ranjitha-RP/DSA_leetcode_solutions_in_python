class Solution(object):
    def addBinary(self, a, b):
        """
        :type a: str
        :type b: str
        :rtype: str
        """
        new_a=int(a,2)
        new_b=int(b,2)
        sum=new_a+new_b
        return bin(sum)[2:]
        
        

        