class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #input is an array AND TARGET, as well as output
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):  #you creat a nested loop. one pointer is in position 0 and the other is in position 1
                if nums[i] + nums[j] == target: #if the collection with pointer I and J equal the target, return those numbers
                    return[i, j]
        return []