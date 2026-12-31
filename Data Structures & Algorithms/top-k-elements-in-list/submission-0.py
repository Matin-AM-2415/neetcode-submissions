class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        Count = {}

        for num in nums:
            Count[num] = Count.get(num, 0) + 1

        for i in range(k):
            frequent = max(Count, key=Count.get)
            res.append(frequent)
            Count.pop(frequent)

        return res
