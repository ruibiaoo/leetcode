class FreqStack:

    def __init__(self):
        self.stack = []
        self.counter = {}

    def push(self, val: int) -> None:
        self.stack.append(val)
        if val not in self.counter.keys():
            self.counter[val] = 0
        self.counter[val] += 1

    def pop(self) -> int:
        arr = sorted(self.counter.items(), key = lambda x: x[1], reverse = True)
        top = [arr[0][0]]
        for i in range(1,len(arr)):
            if arr[0][1] == arr[i][1]:
                top.append(arr[i][0])

        stack2 = []
        while self.stack:
            if self.stack[-1] in top:
                number = self.stack.pop()
                self.counter[number] -= 1
                while stack2:
                    num = stack2.pop()
                    self.stack.append(num)
                return number
            else:
                number = self.stack.pop()
                stack2.append(number)


        


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()