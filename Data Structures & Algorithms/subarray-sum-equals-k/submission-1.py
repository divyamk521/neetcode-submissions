class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res,cur_sum=0,0
        prefix_sum={0:1}

        for num in nums:
            cur_sum+=num
            needed=cur_sum-k
            if needed in prefix_sum:
                res+=prefix_sum[needed]
            prefix_sum[cur_sum]=prefix_sum.get(cur_sum,0)+1
        return res