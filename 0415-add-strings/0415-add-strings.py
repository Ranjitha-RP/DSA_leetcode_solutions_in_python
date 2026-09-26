class Solution(object):
    def addStrings(self, num1, num2):
        """
        :type num1: str
        :type num2: str
        :rtype: str
        """
        res = []
        carry = 0
        
        # Pointers starting at the rightmost digit of both strings
        i, j = len(num1) - 1, len(num2) - 1
        
        # Loop as long as there are digits to process or a carry remains
        while i >= 0 or j >= 0 or carry:
            # Convert character to digit using ASCII math (ord)
            digit1 = ord(num1[i]) - ord('0') if i >= 0 else 0
            digit2 = ord(num2[j]) - ord('0') if j >= 0 else 0
            
            # Calculate sum of the column and the new carry
            column_sum = digit1 + digit2 + carry
            carry = column_sum // 10
            res.append(str(column_sum % 10))
            
            # Move pointers left
            i -= 1
            j -= 1
            
        # The digits were added right-to-left, so reverse the result
        return "".join(res[::-1])
        