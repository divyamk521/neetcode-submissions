class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        seen=set()
        l=0
        res=0
        w_sum=0

        for r in range(len(nums)):
            while nums[r] in seen or r-l+1> k:
                seen.remove(nums[l])
                w_sum-=nums[l]
                l+=1
            seen.add(nums[r])
            w_sum+=nums[r]

            if r-l+1==k:
                res=max(res,w_sum)
        return res
        