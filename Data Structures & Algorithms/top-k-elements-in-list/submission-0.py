class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #get frequency
        freq = {}

        for num in nums:
            freq[num]=freq.get(num,0)+1

        arr =[]
        for i,value in freq.items():
            arr.append([value,i])
        arr.sort()

        res=[]
        while len(res)!=k:
            res.append(arr.pop()[1])
        return res
            

        