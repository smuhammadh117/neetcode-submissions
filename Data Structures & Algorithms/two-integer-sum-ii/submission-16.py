class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # nums = set(numbers)


        # for num in numbers:
        #     if (target-num) in nums:
        #         if (target-num) != num:
        #             return [1+numbers.index(num),1+numbers.index(target-num)]

        #         if (target-num) == num:
        #             return [1+numbers.index(num),2+numbers.index(target-num)]
              

        #     if num == numbers[-1]:
        #         return False

        l = 0
        r = len(numbers) - 1
        sum = None

        while target != sum:
            sum = numbers[l] + numbers[r]

            if sum < target:
                l += 1
 
            if sum > target:
                r -= 1
            
            if l == r:
                return False
            
            if sum == target:
                return [l+1, r+1]


