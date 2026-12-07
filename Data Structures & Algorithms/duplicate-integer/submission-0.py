class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        store_hash = set(nums)
        if len(store_hash)  != len(nums):
            return True
        return False
        