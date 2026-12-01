class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen=set()#initialize empty dict

        for num in nums:#iterate through each number
            if num in seen:
                return True#if present return True
            seen.add(num) 
        return False#or else return False

