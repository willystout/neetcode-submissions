from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        charMap = defaultdict(list)

        for s in strs:
            intCount = [0] * 26
            for c in s:
                intCount[ord(c) - ord('a')] += 1
            charMap[tuple(intCount)].append(s)
        return list(charMap.values())

