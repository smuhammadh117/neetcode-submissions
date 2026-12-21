class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        lcs = set(nums)
        n = len(nums)
        longest = 0

        for i in range(n):
            if (nums[i]-1) not in lcs:
                length = 0
                while (nums[i]+length) in lcs:
                    length += 1
                
                if length > longest:
                    longest = length
        
        return longest
            