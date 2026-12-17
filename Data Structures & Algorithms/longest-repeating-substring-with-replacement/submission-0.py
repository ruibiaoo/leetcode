class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        hashmap = {}
        longest = 0
        left = 0

        for right in range(len(s)):
            if s[right] not in hashmap.keys():
                hashmap[s[right]] = 0
            hashmap[s[right]] += 1

            highest = max(hashmap.values())
            replacements = sum(hashmap.values()) - highest

            while replacements > k:
                hashmap[s[left]] -= 1
                left += 1
                highest = max(hashmap.values())
                replacements = sum(hashmap.values()) - highest
            
            curr = right -left + 1
            longest = max(longest, curr)
        return longest                    
        