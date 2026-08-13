class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        # max_water=0
        # for i in range(len(height)):
        #     for j in range(i+1,len(height)):
        #         width=j-i
        #         ht=min(height[i],height[j])
        #         area=width*ht
        #         max_water=max(max_water,area)

        # return max_water
        max_water=0
        left_pointer=0
        right_pointer=len(height)-1
        while left_pointer<right_pointer:
            width=right_pointer-left_pointer
            ht=min(height[left_pointer],height[right_pointer])
            area=width*ht
            max_water=max(max_water,area)
            if height[left_pointer]<height[right_pointer]:
                left_pointer+=1
            else:
                right_pointer-=1
        return max_water
        