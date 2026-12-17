class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        distance = 0
        ans = []
        
        for i in range(k):
            distance += abs(x - arr[i])
            ans.append(arr[i])
        
        left = 0
        curr = distance
        for right in range(k, len(arr)):
            curr += abs(x - arr[right])
            curr -= abs(x - arr[left])
            left += 1
            if curr < distance:
                distance = curr
                ans = arr[left:right+1]
        return ans

