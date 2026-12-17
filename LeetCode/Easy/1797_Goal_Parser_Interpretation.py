##
# Problem: 1797 - Goal Parser Interpretation
# Difficulty: Easy
# URL: https://leetcode.com/problems/goal-parser-interpretation/
# 
# Description:
# You own a Goal Parser that can interpret a string command. The command consists of an alphabet of "G", "()" and/or "(al)" in some order. The Goal Parser will interpret "G" as the string "G", "()" as the string "o", and "(al)" as the string "al". The interpreted strings are then concatenated in the original order.
# 
# Given the string command, return the Goal Parser's interpretation of command.
# 
#  
# Example 1:
# 
# Input: command = "G()(al)"
# Output: "Goal"
# Explanation: The Goal Parser interprets the command as follows:
# G -> G
# () -> o
# (al) -> al
# The final concatenated result is "Goal".
# 
# 
# Example 2:
# 
# Input: command = "G()()()()(al)"
# Output: "Gooooal"
# 
# 
# Example 3:
# 
# Input: command = "(al)G(al)()()G"
# Output: "alGalooG"
# 
# 
#  
# Constraints:
# 
# 
# 	1 <= command.length <= 100
# 	command consists of "G", "()", and/or "(al)" in some order.
# 
# Sample Test Case:
#   "G()(al)"
##

class Solution(object):
    def interpret(self, command):
        """
        :type command: str
        :rtype: str
        """
        rev = ""
        for i in range(len(command)):
            if command[i] == 'G':
                rev = rev+command[i]

            elif command[i] == '(' and command[i+1] == ')':
                rev = rev+"o"
                i+=1
            elif command[i] == '(' and command[i+1] == 'a'and command[i+2] == 'l' and command[i+3] == ')':
                rev = rev+"al"
        
        return rev
        