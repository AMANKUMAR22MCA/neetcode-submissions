class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        res= {}
        for i,num in enumerate(nums):
            d = target - num
            if d in res:
                return [res[d],i]
            else:    
                res[num]=i
        return []        
   

 
        