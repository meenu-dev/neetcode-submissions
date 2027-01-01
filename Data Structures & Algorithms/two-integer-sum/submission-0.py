class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        
        for i in range(len(nums)):
            diff = target - nums[i]

            if diff in seen:
                response = [seen[diff], i]
                return response
            seen[nums[i]] = i



        
        