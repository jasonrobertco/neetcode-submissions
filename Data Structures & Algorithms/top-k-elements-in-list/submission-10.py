class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #bucket sort
        #build freq counts
        freqnums = dict()
        for num in nums:
            freqnums[num] = freqnums.get(num, 0) + 1
        #make buckets
        buckets = [[] for _ in range(len(nums) + 1)]
        #put into buckets
        for num, freq in freqnums.items():
            buckets[freq].append(num)
        #go backwards
        res = []
        while len(res)<k:
            for b in range(len(buckets)-1, 0, -1):
                for num in buckets[b]:
                    res.append(num)
        return res[:k] #i forgot this syntax
