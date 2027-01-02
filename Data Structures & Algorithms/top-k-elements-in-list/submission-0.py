class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import Counter

        
        counts = Counter(nums)
        result = sorted(counts,reverse=True)[:k]
        return result

        