class Solution(object):
    def plusOne(self, digits):
        """
        :type digits: List[int]
        :rtype: List[int]
        """
        new_list=[]
        for i in digits:
            new_list.append(str(i))
        
        s=''.join(new_list)
        k=s
        l=int(k)+1
        result=[int(x) for x in str(l)]
        return result
        
        