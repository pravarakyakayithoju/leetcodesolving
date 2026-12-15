class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        res=[]
        ans=[]
        a,b=0,0
        dr=[0,1,0,-1]
        dc=[1,0,-1,0]
        rows=len(land)
        cols=len(land[0])
        def dfs(r,c,l):
            for i in range(4):
                nr=r+dr[i]
                nc=c+dc[i]
                if nr>=0 and nc>=0 and nr<rows and nc<cols and land[nr][nc]==1:
                    land[nr][nc]=0
                    l[0]=max(l[0],nr)
                    l[1]=max(l[1],nc)
                    dfs(nr,nc,l)
        for r in range(len(land)):
            for  c in range(len(land[0])):
                if land[r][c]==1:
                    ans=[r,c]
                    l=[r,c]
                    land[r][c]=0
                    dfs(r,c,l)
                    ans.append(l[0])
                    ans.append(l[1])
                    res.append(ans)
        return res

        