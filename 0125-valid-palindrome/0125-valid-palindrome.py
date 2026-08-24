class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        # palindrome=[p.lower() for p in s if p.isalnum()]
        # return palindrome ==palindrome[::-1]

        st = 0
        end = len(s) - 1

        while st < end:
        # Skip non-alphanumeric characters from the left
            while st < end and not s[st].isalnum():
                st += 1

        # Skip non-alphanumeric characters from the right
            while st < end and not s[end].isalnum():
                end -= 1

        # Compare characters ignoring case
            if s[st].lower() != s[end].lower():
                return False

            st += 1
            end -= 1

        return True




        