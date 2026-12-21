class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        # k = len(nums)
        
        # if k<2:
        #     return False

        # for i in range(0,k):
        #     p = target - nums[i]

        #     if p in nums and p != nums[i]:
        #         return [i,nums.index(p)]
            
        #     if p == nums[i]:
        #         nums_c = nums.copy()
        #         nums_c.pop(i)
            
        #         if p in nums_c:
        #             return [i,nums_c.index(p)+1]


        map = {}

        for i,n in enumerate(nums):
            map[n] = i

        for i,n in enumerate(nums):
            p = target - n

            if p in map and map[p] != i:
                return [i,map[p]]
        
        return []