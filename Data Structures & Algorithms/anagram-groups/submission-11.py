from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        charMap = defaultdict()

        for s in strs:
            intCount = [0] * 26
            for c in s:
                intCount[ord(c) - ord('a')] += 1
            if tuple(intCount) in charMap:
                charMap[tuple(intCount)].append(s)
            else:
                charMap[tuple(intCount)] = [s]
        return list(charMap.values())

