class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2): return False

        countForS1 = [0]*26
        for c in s1:
            countForS1[ord(c) - ord('a')] += 1

        res = []
        for i in range(len(s2)):
            currWord = s2[i:i+len(s1)]
            count = [0]*26
            for c in currWord:
                count[ord(c) - ord('a')] += 1
            res.append(count)
        return countForS1 in res
