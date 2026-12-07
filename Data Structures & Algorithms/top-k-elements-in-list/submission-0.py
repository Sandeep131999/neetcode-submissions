class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        count = {}
        frequency = []
        for num in nums:
            count[num]=count.get(num,0)+1
        frequency = sorted(count, key=count.get, reverse=True)
        return(frequency[0:k])


            