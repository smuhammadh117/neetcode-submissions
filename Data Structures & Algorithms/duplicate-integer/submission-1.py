class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        # nums.sort()
        # k = len(nums)

        # if k == 1:
        #     return False

        # else:
        #     for i in range(0,k):
        #         if nums[i] == nums[i-1]:
        #             return True

        # return False


        seen = set()

        for num in nums:
            if num in seen:
                return True
            else:
                seen.add(num)
        
        return False