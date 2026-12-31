class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mymap = dict()
        for n in nums:
            mymap[n] = mymap.get(n, 0) + 1
        mybuckets = [[] for _ in range(len(nums)+1)]

        for numid, freq in mymap.items():
            mybuckets[freq].append(numid)
        
        out = []
        for idx in range(len(mybuckets)-1, 0, -1):
            for num in mybuckets[idx]:
                out.append(num)
                if len(out) == k:
                    return out