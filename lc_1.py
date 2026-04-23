class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #哈希表法：遍历数组，用字典存储已经见过的数，查找当前数的complement
        num_dict = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in num_dict:
                return [num_dict[complement], i]
            num_dict[num] = i