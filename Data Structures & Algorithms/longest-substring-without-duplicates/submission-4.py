class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        visited_set = set()

        i = 0
        max_len = 0
        for j in range(len(s)):
            if s[j] not in visited_set:
                visited_set.add(s[j])
            else:
                while s[j] in visited_set:
                    visited_set.remove(s[i])
                    i += 1
                visited_set.add(s[j])

            max_len = max(max_len, j - i + 1)


        return max_len