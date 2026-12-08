class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        arr = []
        for p, s in zip(position, speed):
            arr.append((p, (target - p) / s))
        
        arr = sorted(arr, key = lambda x:x[0], reverse = True)
        
        stack = []
        ans = 1
        for p, t in arr:
            if stack and t > stack[-1]:
                ans +=1
                stack.append(t)
            elif len(stack) == 0:
                stack.append(t)
        return ans