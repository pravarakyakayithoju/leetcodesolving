class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res=[]
        ans=[]
        n=len(nums)
        def rec(i,ans):
            if i>=n:
                res.append(ans.copy())
                return 
            ans.append(nums[i])
            rec(i+1,ans)
            ans.remove(nums[i])
            rec(i+1,ans)

        rec(0,ans)
        return res