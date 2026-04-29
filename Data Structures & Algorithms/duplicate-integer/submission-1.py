class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        #The porblem is taking in an array, list, whatever.
        #the output is a boolean
        #if then
        #oh. it's a dictionary.


        for i in range(len(nums)):    
            for j in range(i + 1, len(nums)):
                if nums[i] == nums[j]:
                    return True
        return False