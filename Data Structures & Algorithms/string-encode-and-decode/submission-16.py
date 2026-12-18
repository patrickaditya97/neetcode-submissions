class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for s in strs:
            len_ = len(s)
            str_ = "{}#{}".format(len_, s)
            result += str_

        return result

    def decode(self, s: str) -> List[str]:
        i = 0
        result = []
        while i < len(s):
            j = s.find("#", i)
            size = int(s[i:j])
            i = j + 1
            result.append(s[i: i + size])
            i = i + size

        return result

