# https://leetcode.com/problems/is-subsequence

class Solution:
    def isSubsequence(self, substring: str, candidate: str) -> bool:

        cand_ptr = substr_ptr = 0

        while cand_ptr < len(candidate):
            current = candidate[cand_ptr]

            if substr_ptr < len(substring) and current == substring[substr_ptr]:
                substr_ptr += 1

            cand_ptr += 1

        return substr_ptr == len(substring)
