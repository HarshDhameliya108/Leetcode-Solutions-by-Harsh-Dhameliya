class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        # brute force :-
        # cheak for every element by comparing it with others and if their are any match then just return false.
        # TC - n^2
        # SC - 1

        # better :-
        # sort the array and then in just one iteration we can find that if any dupicates are their then they will be on side of each other.
        # TC - n log(n)
        # SC - 1

        # Optimal :-
        # if we create a hashset then it can store new values and also tell if that value is already their.
        # TC - n
        # SC - n
        
        hashset = set()

        for n in nums:
            if n in hashset:
                return True
            hashset.add(n)
        return False
