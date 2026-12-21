class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        fre = defaultdict(int)

        for num in nums:
            fre[num] += 1
        
    
        return sorted(fre,key = fre.get, reverse = True)[0:k]