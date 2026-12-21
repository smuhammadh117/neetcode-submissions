class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        nums = set(numbers)

        dup = defaultdict(int)

        for i in range(len(numbers)):
            dup[numbers[i]] += 1
        

        for num in numbers:
            if (target-num) in nums:
                if (target-num) != num:
                    return [1+numbers.index(num),1+numbers.index(target-num)]

                if (target-num) == num:
                    if dup[num] >=2:
                        j = numbers.index(num)
                        numbers.pop(j)
                        return [1+numbers.index(num),2+numbers.index(target-num)]
              

            if num == numbers[-1]:
                return False