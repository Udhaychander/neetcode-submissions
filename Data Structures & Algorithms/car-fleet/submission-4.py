class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pair = []
        for i in range(len(position)):
            pair.append([position[i], speed[i]])
        res=[]
        for p,s in sorted(pair):
            res.append((target-p)/s)
            while len(res)>=2 and res[-1]>=res[-2]:
                res.pop(-2)
        return len(res)