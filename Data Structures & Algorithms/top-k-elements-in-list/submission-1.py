class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import Counter

        counts = Counter(nums)
        result = sorted(counts.items(),reverse=True, key=lambda x:x[1])[:k]
        final_result = [num for num, count in result]
        return final_result

        