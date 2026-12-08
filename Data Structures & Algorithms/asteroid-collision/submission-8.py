class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        res = []
        for a in asteroids:
            while res and a < 0 and res[-1] > 0:
                t = res[-1] + a
                if t == 0:
                    res.pop()
                    a = 0
                elif t > 0:
                    a = 0
                else:
                    res.pop()
            if a != 0:
                res.append(a)
        return res