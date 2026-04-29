class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        #output is a boolean
        #input is an array

        seen = set()
        for number in nums:
            if number in seen:
                return True
            seen.add(number)
        return False