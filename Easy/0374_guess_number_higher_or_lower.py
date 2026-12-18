# https://leetcode.com/problems/guess-number-higher-or-lower

# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

from decimal import Decimal, ROUND_HALF_UP

class Solution:

    def guessNumber(self, n: int) -> int:

        rptr = n
        lptr = 1
        candidate = (rptr + lptr) // 2
        correct = guess(candidate)
        print(f"lptr: {lptr} | rptr {rptr} | candidate {candidate} | correct: {correct}")

        while correct != 0 and candidate > 0 and candidate <= n:
            
            if correct > 0: 
                # Guess was lower than the number
                lptr = candidate + 1
            elif correct < 0: 
                # Guess was higher than the number
                rptr = candidate - 1

            candidate = (rptr + lptr) // 2
            correct = guess(candidate)
            print(f"lptr: {lptr} | rptr {rptr} | candidate {candidate} | correct: {correct}")

        return candidate
