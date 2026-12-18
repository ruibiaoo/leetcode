class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""

        hashmap = {}
        dictionary = {}

        for letter in t:
            hashmap[letter] = hashmap.get(letter, 0) + 1

        have = 0
        need = len(hashmap)

        shortest = float("inf")
        best_left = 0
        left = 0

        for right in range(len(s)):
            char = s[right]
            dictionary[char] = dictionary.get(char, 0) + 1

            if char in hashmap and dictionary[char] == hashmap[char]:
                have += 1

            while have == need:
                length = right - left + 1

                if length < shortest:
                    shortest = length
                    best_left = left

                dictionary[s[left]] -= 1

                if s[left] in hashmap and dictionary[s[left]] < hashmap[s[left]]:
                    have -= 1

                left += 1

        if shortest == float("inf"):
            return ""

        return s[best_left:best_left + shortest]