class Solution(object):
    def interpret(self, command):
        """
        :type command: str
        :rtype: str
        """
        # result=[]
        # i=0
        # while i<len(command):
        #     if command[i]=='G':
        #         result.append('G')
        #     elif command[i]=='(' and command[i+1]==")":
        #         result.append('o')
        #         i+=2
        #     else:
        #         result.append('al')
        #         i+=4
        # return "".join(result)
        return command.replace("()", "o").replace("(al)", "al")

        
        