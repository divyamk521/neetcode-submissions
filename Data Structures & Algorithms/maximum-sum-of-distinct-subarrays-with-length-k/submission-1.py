class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        count=defaultdict(int)
        l=0
        res=0
        w_sum=0

        for r in range(len(nums)):
            w_sum+=nums[r]
            count[nums[r]]+=1

            if r-l+1>k:
                count[nums[l]]-=1
                if count[nums[l]]==0:
                    del count[nums[l]]
                w_sum-=nums[l]
                l+=1
            if r-l+1==k and len(count)==k:
                res=max(res,w_sum)
        return res
        
