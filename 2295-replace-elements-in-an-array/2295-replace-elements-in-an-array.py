class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        x={}
        
        for i in range(len(nums)):
            x[nums[i]]=i
        for i in operations:
            a=x[i[0]]
            del x[i[0]]
            x[i[1]]=a
    
        for v,i in x.items():
            nums[i]=v
        return nums
            
        
        