class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        count1 = {} # character frequencies of s1
        for c in s1:
            count1[c] = 1 + count1.get(c, 0)

        need = len(count1)
        for i in range(len(s2)):
            count2, cur = {}, 0
            for j in range(i, len(s2)):
                # character frequencies of s2
                count2[s2[j]] = 1 + count2.get(s2[j], 0)
                # current substring of s2 cannot construct s1
                if count1.get(s2[j], 0) < count2[s2[j]]:
                    break
                # match frequency for current character
                if count1.get(s2[j], 0) == count2[s2[j]]:
                    cur += 1
                # found permutation of s1
                if cur == need:
                    return True
        return False