class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        myMap = {i: i for i in nums }

        # print(len(nums), len(myMap))

        return not(len(nums) == len(myMap))



