class Solution:
    def minimumDifference(self, nums: List[int], k: int) -> int:
        nums = sorted(nums) 
        i = 0 
        Current_difference = nums[i + k-1] - nums[i] 
        Minimum=Current_difference
        for i in range(0,len(nums)-k+1):
            Current_difference = nums[i + k-1] - nums[i] 
            if Current_difference<=Minimum:
                 Minimum=Current_difference
        return Minimum
