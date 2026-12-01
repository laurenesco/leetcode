class Solution:
    def reverseParentheses(self, s: str) -> str:
        substrs = {}
        lptr = rptr = depth = 0
        solution = ''

        # Iterate over input, stacking substrs until central substr is reached
        while lptr < len(s):

            # When a substring is found
            if s[lptr] != '(':
                rptr = lptr

                # Find next brace
                while s[rptr] != '(' and s[rptr] != ')':
                    rptr += 1
                    
                    if rptr == len(s):
                        return s
                
                # Depending on next brace type (open or closing...)
                if s[rptr] == '(':
                    # Stack substr
                    substrs[depth] = s[lptr:rptr]
                    depth += 1
                    print(f"depth {depth}")
                    lptr = rptr

                elif s[rptr] == ')':
                    # Central substr
                    solution = s[lptr:rptr]
                    solution = solution[::-1]
                    lptr = rptr = rptr + 1
                    depth -= 1
                    print(f"depth {depth}")
                    break                    

                else:
                    raise ValueError(f'Unexpected token at rptr: {s[rptr]}')
            else:
                depth += 1
                print(f"depth {depth}")

            lptr += 1

        # Iterate over input, popping substrs until solution is complete
        while rptr < len(s):
            
            # If closing a depth level
            if s[rptr] == ')':
                # print(f"current solution: {solution}")
                # print(f"prepending: {substrs.get(depth, '')}")
                # print(f"appending: {s[lptr:rptr]}")

                # Prepend and append substring and reverse
                solution = substrs.get(depth, '') + solution + s[lptr:rptr]
                solution = solution[::-1]
                depth -= 1
                print(f"depth {depth}")
                lptr += 1

                print(f"new solution: {solution}, rptr: {rptr}") 

            rptr += 1

        if s[-1] != ')':
            # Prepend and append substring
            solution = substrs.get(depth, '') + solution + s[-1]

        elif s[0] != '(':
            # Prepend and append substring
            solution = substrs.get(depth, '') + solution + ''

        return solution


