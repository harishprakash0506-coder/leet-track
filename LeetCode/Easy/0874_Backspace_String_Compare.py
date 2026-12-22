##
# Problem: 0874 - Backspace String Compare
# Difficulty: Easy
# URL: https://leetcode.com/problems/backspace-string-compare/
# 
# Description:
# Given two strings s and t, return true if they are equal when both are typed into empty text editors. '#' means a backspace character.
# 
# Note that after backspacing an empty text, the text will continue empty.
# 
#  
# Example 1:
# 
# Input: s = "ab#c", t = "ad#c"
# Output: true
# Explanation: Both s and t become "ac".
# 
# 
# Example 2:
# 
# Input: s = "ab##", t = "c#d#"
# Output: true
# Explanation: Both s and t become "".
# 
# 
# Example 3:
# 
# Input: s = "a#c", t = "b"
# Output: false
# Explanation: s becomes "c" while t becomes "b".
# 
# 
#  
# Constraints:
# 
# 
# 	1 <= s.length, t.length <= 200
# 	s and t only contain lowercase letters and '#' characters.
# 
# 
#  
# Follow up: Can you solve it in O(n) time and O(1) space?
# 
# Sample Test Case:
#   "ab#c"
#   "ad#c"
##

class Solution(object):
    def backspaceCompare(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        a = ""
        b = ""

        for i in range(len(s)):
            if s[i] == '#':
                a =  a[:-1]

            else:
                a = a + s[i]

        for i in range(len(t)):
            if t[i] == '#':
                 b = b[:-1]

            else:
                b = b+t[i]

        if a==b:
            return True

        else:
            return False
        