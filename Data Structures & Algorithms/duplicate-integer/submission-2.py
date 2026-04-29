class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        #input is a list
        #output is T/F
        #I am to check if a number appears more than once
            #TRU if yes
            #False if no duplicates
            #hashset - how to use a hashset?

        hashset = set() #creating the set
        
        for n in nums:  #for element in the list nums
            if n in hashset: #if there is a number that goes into the hashset, return true.
            #sets do not allow for duplicates btw. 
                return True
            hashset.add(n)
        return False