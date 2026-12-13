class Solution:
    def isPalindrome(self, s: str) -> bool:
        l = 0
        r = len(s) -1
        alpha = "abcdedfghijklmnopqrstuvwxyz0123456789"

        while l < r:
            while l < r and s[l].lower() not in alpha:
                l += 1
            while l < r and s[r].lower() not in alpha:
                r -= 1
            if s[l].lower() != s[r].lower():
                return False
            l, r = l + 1, r - 1

        return True
        