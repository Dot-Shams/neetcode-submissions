class Solution:
    def isPalindrome(self, s: str) -> bool:
        "Palindrome. Input is string, output is boolean"
        "The way to solve this is by reordering the sequence of strings"

        "needs a loop"

        
        '''
        rev = "" 
        for letter in s:
            if letter.isalnum():
                rev += letter.lower()
        
        return rev == rev[::-1] solution from neet
        '''

        left = 0
        right = len(s) - 1

        while left < right:

            while left < right and not s[left].isalnum():
                left += 1

            while left < right and not s[right].isalnum():
                right -= 1

            if s[left].lower() != s[right].lower():
                return False

            left += 1   # ← advance pointers to check next pair
            right -= 1  # ←

        return True  # ← only reached if all pairs matched
