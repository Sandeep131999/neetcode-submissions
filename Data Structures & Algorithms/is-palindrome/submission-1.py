class Solution:
    def isPalindrome(self, s: str) -> bool:

        trim_s = ""
        reverse_s = ""
        for i in s:
            if i.isalnum():
                trim_s += i
            
        for i in range(len(trim_s)-1,-1,-1):
            reverse_s += trim_s[i]

        if  trim_s.lower() == reverse_s.lower():
            return True
        else:
            return False