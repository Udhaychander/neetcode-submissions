class Solution:
    def isValid(self, s: str) -> bool:
        store = {'{': '}', '(': ')', '[': ']'}
        res = []
        for c in s:
            if c in store:
                res.append(c)
            else:
                if not res or store[res[-1]] != c:
                    return False
                res.pop()
        return not res