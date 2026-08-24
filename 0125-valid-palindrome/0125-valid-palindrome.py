class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        palindrome=[p.lower() for p in s if p.isalnum()]
        return palindrome ==palindrome[::-1]




        