class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        streak = 0
        seen = set()
        left = 0

        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left += 1
            longest = right - left + 1
            streak = max(streak, longest)
            seen.add(s[right])
        return streak
        