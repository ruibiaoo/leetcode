class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans = []
        cycle = 2* len(nums) 

        for i in range(cycle):
            i = i % len(nums)
            ans.append(nums[i])
        return ans

        