class Solution:
    def findTheWinner(self, n: int, k: int) -> int:
        ans=[]
        for i in range(1,n+1):
            ans.append(i)
        
            
        def remove(ans,k,pos):
            if len(ans)==1:
                return
            pos=pos+k-1
            pos%=len(ans)
            ans.pop(pos)
            
            
            return remove(ans,k,pos)
        x=remove(ans,k,0)
        return ans[0]