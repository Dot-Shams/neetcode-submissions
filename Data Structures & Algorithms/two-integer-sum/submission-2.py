class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        indecies = {}

        for i, n in enumerate(nums):
            diff = target - n
            if diff in indecies:
                return[indecies[diff], i]
            indecies[n] = i
