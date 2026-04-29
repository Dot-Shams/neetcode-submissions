class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #inputs s and t. 2 inputs
        #output: T/F
        #I am to see if the same amount of characters appear.
        # a set wouldn't make sense because it removes duplicates. racecar has duplicate letters.

        if len(s) != len(t):
            return False #edgecase

        countS, countT = {}, {}

        for i in range(len(s)):
            countS[s[i]] = 1 + countS.get(s[i], 0)  #<-- this is the increment. i'm unfamilar with the get function though. but it's related to dictionary
            countT[t[i]] = 1 + countT.get(t[i], 0)

        for c in countS: #this is for building the hashmap and reading through the dictonary
            #^
            #this identifies the keys in the dictionary
            if countS[c] != countT.get(c, 0): #again the get function is more so as ajust in case
                return False
        return True #this is for exiting the loop.