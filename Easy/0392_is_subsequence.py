# https://leetcode.com/problems/is-subsequence

class Solution:
    def isSubsequence(self, substring: str, candidate: str) -> bool:

        substr_ptr = cand_ptr = 0
        
        while substr_ptr < len(substring) and cand_ptr < len(candidate):
            compare = substring[substr_ptr]

            while cand_ptr < len(candidate):
                current = candidate[cand_ptr]

                if current == compare:
                    cand_ptr += 1
                    break

                cand_ptr += 1

            if current == compare:
                substr_ptr += 1

        return substr_ptr == len(substring)
