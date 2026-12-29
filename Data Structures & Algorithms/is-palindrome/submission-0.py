class Solution:
    def isPalindrome(self, s: str) -> bool:
        joined = ''

        for x in s:
            if x.isalnum():
                joined += x.lower()
        
        return (joined == joined[::-1])
        
