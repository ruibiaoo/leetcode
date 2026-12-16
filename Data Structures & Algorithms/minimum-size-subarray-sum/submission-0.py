class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        left = 0
        ans = 1000000
        
        curr = 0
        for right in range(len(nums)):
            curr += nums[right]

            while curr >= target:
                length = right - left + 1
                ans = min(length, ans)
                curr -= nums[left]
                left += 1
        
        if ans == 1000000:
            return 0
        else:
            return ans