class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # sol 1 :- we will create hash map for both the strings and then assign numver of word count in each string if values of both hash map are equal to each other then it is an anagram

        # TC - s + t
        # SC - s + t


        # if len(s) != len(t):
        #     return False
        
        # countS, countT = {}, {}

        # for i in range(len(s)):
        #     countS[s[i]] = 1 + countS.get(s[i], 0)
        #     countT[t[i]] = 1 + countT.get(t[i], 0)

        # for c in countS:
        #     if countS[c] != countT.get(c, 0):
        #         return False
        
        # return True


        # for same thing we can use shortcut like Counter datastructure that is a hash map that count automatically

        # return Counter(s) == Counter(t)


        # Solution 2
        # if we sort the s and t then they will same string in case of anagram 

        # TC - n log(n)
        # SC - 1

        return sorted(s) == sorted(t)



         