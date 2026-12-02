# https://leetcode.com/problems/reverse-substrings-between-each-pair-of-parentheses/description/

class Solution:
    def reverseParentheses(self, s: str) -> str:
        substr = ''
        stack = []

        for ltr in s:
            if ltr == '(':
                stack.append(substr)
                substr = ''
                
            elif ltr == ')':
                substr = stack.pop() + substr[::-1]

            else:
                substr += ltr

        return substr


