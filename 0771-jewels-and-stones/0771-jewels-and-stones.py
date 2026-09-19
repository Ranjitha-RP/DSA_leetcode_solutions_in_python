class Solution(object):
    def numJewelsInStones(self, jewels, stones):
        """
        :type jewels: str
        :type stones: str
        :rtype: int
        """
        
        # li_jewels=list(jewels)
        # li_stones=list(stones)
        # count=0
        # for i in range(len(stones)):
            
        #     if li_stones[i] in li_jewels:
        #         count+=1
        # return 
        jewels=set(jewels)
        count=0
        for stone in stones:
            if stone in jewels:
                count+=1
        return count

        