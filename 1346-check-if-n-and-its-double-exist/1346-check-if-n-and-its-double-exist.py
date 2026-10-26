class Solution(object):
    def checkIfExist(self, arr):
        """
        :type arr: List[int]
        :rtype: bool
        """
        # seen = set()
        
        # for num in arr:
            
        #     if num * 2 in seen or (num % 2 == 0 and num // 2 in seen):
        #         return True
        #     seen.add(num)
            
        # return False

        arr.sort()
        n=len(arr)

        for i in range(n):
            target=arr[i]*2

            left,right=0,n-1
            while left<=right:
                mid=left+(right-left)//2

                if arr[mid]==target:
                    if mid !=i:
                        return True
                    else:
                        if  mid+1<n and arr[mid+1]==target:
                            return True
                        if mid-1>=0 and arr[mid-1]==target:
                            return True
                        break
                elif arr[mid]<target:
                    left=mid+1
                else:
                    right=mid-1

        return False


        