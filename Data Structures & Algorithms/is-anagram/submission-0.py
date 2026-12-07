class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        so_s = sorted(s)
        so_t = sorted(t)
        if so_s == so_t : 
            return True 
        return False
      