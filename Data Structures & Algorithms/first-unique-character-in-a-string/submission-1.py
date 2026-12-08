class Solution:
    def firstUniqChar(self, s: str) -> int:
        count = defaultdict(int)
        for i in s:
            count[i] += 1
        for idx, i in enumerate(s):
            if count[i] == 1:
                return idx
        return -1
