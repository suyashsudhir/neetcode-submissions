class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        for x in nums:
            counts[x] = counts.get(x, 0) + 1
        sorted_counts = dict(sorted(counts.items(), key=lambda item:    item[1],           reverse=True))
        
        return list(sorted_counts.keys())[:k]
        

        