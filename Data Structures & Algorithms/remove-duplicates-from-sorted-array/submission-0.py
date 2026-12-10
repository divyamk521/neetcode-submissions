class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        temp = sorted(set(nums))
        nums[:len(temp)]=temp
        return len(temp)