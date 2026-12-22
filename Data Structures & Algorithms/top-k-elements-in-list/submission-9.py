class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #attempting bucket list sort
        #bucket index:list freq:values
        #build dict
        num_freq = dict()
        for n in nums:
            num_freq[n] = num_freq.get(n, 0) + 1
        #build buckets
        #buckets = []
        #do i have to make the empty buckets lists first?
        buckets = [[] for _ in range(len(nums)+1)] #make as many buckets as possible had to look this syntax up
        for num, freq in num_freq.items():
            buckets[freq].append(num)
        #go backwards
        output = []
        for b in range(len(buckets)-1, 0, -1):
            for num in buckets[b]:
                output.append(num)
                if len(output) == k:
                    return output
        
        
        