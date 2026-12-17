class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for string in strs:
            res += str(len(string)) + "#" + string
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        index = 0

        while index < len(s):
            j = index
            while s[j] != "#": # accumulating the length of string
                j += 1
            length = int(s[index:j]) # length of the string
            index = j + 1 # start of the string
            j = index + length # end of the string
            res.append(s[index:j]) # append string to res
            index = j # update index
        return res