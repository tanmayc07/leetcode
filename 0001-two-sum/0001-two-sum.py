class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hm = defaultdict()

        for i, num in enumerate(nums):
            if target-num in hm:
                return [i, hm.get(target-num)]
            else:
                hm[num] = i
        
        return [0, 0]