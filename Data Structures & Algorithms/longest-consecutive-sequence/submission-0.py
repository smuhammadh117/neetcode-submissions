class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        lcs = set(nums)
        longest = 0

        for num in nums:
            if (num - 1) not in lcs:
                length = 0
                while (num+length) in lcs:
                    length += 1

                if length > longest:
                    longest = length
        
        return longest
            