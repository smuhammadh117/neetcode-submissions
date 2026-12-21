class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        las = defaultdict(list)

        for word in strs:
            c = [0] * 26

            for ch in word:
                c[ord(ch) - ord('a')] += 1

            las[tuple(c)].append(word)

        return list(las.values())


        