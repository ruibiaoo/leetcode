class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
            
        hashmap = {}

        for i in range(len(s1)):
            if s1[i] not in hashmap.keys():
                hashmap[s1[i]] = 0
            hashmap[s1[i]] += 1
        
        right = len(s1) - 1
        curr = {}

        for j in range(0, right+1):
            if s2[j] not in curr.keys():
                curr[s2[j]] = 0
            curr[s2[j]] += 1
        
        if curr == hashmap:
            return True
            
        left = 0
        for k in range(right+1, len(s2)):
            if s2[k] not in curr.keys():
                curr[s2[k]] = 0
            curr[s2[k]] += 1
            curr[s2[left]] -= 1

            if curr[s2[left]] == 0:
                del curr[s2[left]]

            left+= 1
            if curr == hashmap:
                return True
        return False