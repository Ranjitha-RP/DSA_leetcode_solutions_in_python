class Solution(object):
    def fairCandySwap(self, aliceSizes, bobSizes):
        """
        :type aliceSizes: List[int]
        :type bobSizes: List[int]
        :rtype: List[int]"""
        alice_total=sum(aliceSizes)
        bob_total=sum(bobSizes)
        diff=(bob_total-alice_total)//2
        bob_set=set(bobSizes)
        for x in aliceSizes:
            y = x + diff
            if y in bob_set:
                return[x,y]