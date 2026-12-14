class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        l=0
        res=0
        cur_sum=0
        count=defaultdict(int)

        for r in range(len(nums)):
            cur_sum+=nums[r]
            count[nums[r]]+=1

            if r-l+1>k:
                count[nums[l]]-=1
                if count[nums[l]]==0:
                    del count[nums[l]]

                cur_sum-=nums[l]
                l+=1

            if r-l+1==k and len(count)==k:
                res=max(res,cur_sum)
        return res

        
