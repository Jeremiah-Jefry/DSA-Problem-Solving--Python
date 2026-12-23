
class Solution:
    def isPalindrome(self, x: int) -> bool:

        if x < 0:
            return False

        current = x
        reversed = 0

        while current > 0:
            digit = current % 10
            reversed = reversed * 10 + digit
            current //= 10

        return x == reversed
