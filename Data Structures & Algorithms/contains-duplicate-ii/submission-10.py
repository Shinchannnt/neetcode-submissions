class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        left=0
        right=2
        if k==0:
            return False
        if k>len(nums):
            k=len(nums)
        if len(nums)==1:
            return False
        
        if k==len(nums):
            if nums[0] in nums:
                return True
            else:
                return False
       
        for right in range(k,len(nums)):
            left=left+1
            window=nums[left:right+1]
            if nums[left-1] in window:
                return True
            if right==len(nums)-1:
                if nums[len(nums)-k] in nums[left+1:right]:
                    return True
            
        return False
                