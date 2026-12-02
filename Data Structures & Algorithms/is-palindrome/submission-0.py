class Solution:
    def isPalindrome(self, s: str) -> bool:
        # first need to strip down the string into purely characters
        LC = s.lower() # lowercase
        stripped = "".join(char for char in LC if char.isalnum()) # stripped list, purely alphanumerical

        left = 0
        right = len(stripped) - 1

        while left < right:
            if stripped[left] != stripped[right]:
                return False

            right -= 1
            left += 1

        return True


        