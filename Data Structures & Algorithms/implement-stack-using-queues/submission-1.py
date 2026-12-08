class MyStack:

    def __init__(self):
        self.store=[]

    def push(self, x: int) -> None:
        self.store.append(x)

    def pop(self) -> int:
        res=self.store.pop()
        return res

    def top(self) -> int:
        ans=self.store[-1]
        return ans

    def empty(self) -> bool:
        if self.store==[]:
            return True
        else:
            return False
# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()