class Solution:
    def reverseParentheses(self, s: str) -> str:
        substrs = {}
        lptr = 0
        depth = 0

        # Iterate over input, stacking substrs until central substr is reached
        while lptr < len(s):

            if s[lptr] != '(':
                rptr = lptr

                # Find next brace
                while s[rptr] != '(' and s[rptr] != ')' 
                    rptr += 1
                
                # Depending on next brace type (open or closing...)
                if s[rptr] = '(':
                    # Stack substr
                    substrs[depth] = s[lptr:rptr]
                    depth += 1
                    lptr = rptr

                elif s[rptr] = ')':
                    # Central substr
                    solution = s[lptr:rptr]

                    # 

                else
                    raise ValueError(f'Unexpected token at rptr: {s[rptr]}')

            lptr += 1
