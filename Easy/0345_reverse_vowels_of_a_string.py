# https://leetcode.com/problems/reverse-vowels-of-a-string

class Solution:

    VOWELS = {'a', 'e', 'i', 'o', 'u'}

    def reverseVowels(self, s: str) -> str:
        vowels = []
        indices = []

        for idx, ltr in enumerate(s):
            if ltr.lower() in self.VOWELS:
                vowels.append(ltr)
                indices.append(idx)

        solution = list(s)
        for idx in indices:
            solution[idx] = vowels.pop()

        return ''.join(solution)
