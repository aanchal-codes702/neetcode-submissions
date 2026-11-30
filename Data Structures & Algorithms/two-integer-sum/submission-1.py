class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        
        a=len(nums)
        
        
         

        for x in range(0,a):
            for y in range (x+1,a):
                if nums[x]+nums[y]== target:
                    
                    return [x,y]

        
        