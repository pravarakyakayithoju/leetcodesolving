class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        x=set()
        for i in bulbs:
            if i in x:
                x.remove(i)
            else:
                x.add(i)
        x=list(x)
        x.sort()
        return x
        