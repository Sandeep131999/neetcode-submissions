class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #Bucket sort
        count = {}
        frequency = [[]for i in range(len(nums)+1)]
        for num in nums:
            count[num]= 1 + count.get(num,0)

        for n,c in count.items():
            frequency[c].append(n) 

        result = []
        # list[start:stop:step]
        for i in range(len(frequency)-1,0,-1):
           for n in frequency[i]:
            result.append(n)
            if len(result) == k:
                return result

                


            