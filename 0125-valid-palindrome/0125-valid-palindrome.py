class Solution:
    def isPalindrome(self, s: str) -> bool:
        # sol - 1 - this is short cut in which we are using etra memory in createing newStr and reverse newStr and also using buit in funtion

        # newStr = ""

        # for c in s:
        #     if c.isalnum():
        #         newStr += c.lower()
        # return newStr == newStr[::-1]


        # sol - 2 we will use 2 pointers and then cheak every element form left and right if they are not equal then we will return false, we will cheak l and r is alphanum or we will move the pointer

        l , r = 0, len(s)-1

        while l < r:
            while l < r and not self.isalphanum(s[l]):
                l +=1
            while r > l and not self.isalphanum(s[r]):
                r -=1
            if s[l].lower() != s[r].lower():
                return False
            l += 1
            r -= 1
        return True
    
    def isalphanum(self, c):
        return (ord("A") <= ord(c) <= ord("Z") or
                ord("a") <= ord(c) <= ord("z") or
                ord("0") <= ord(c) <= ord("9"))


