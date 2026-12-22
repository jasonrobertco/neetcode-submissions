#alternative but cheating from collections import coutner

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #arr nums int k
        mymap = dict()

        for n in nums:
            mymap[n] = mymap.get(n, 0) + 1
        #mymap.sort() #sort in place returns none
        #how do i sort by the values?
        #sorted.mymap() #returns sorted liste
        #for i in range(k):


        # Sort keys by their values in descending order
        sorted_keys = sorted(mymap, key=mymap.get, reverse=True)
        
        # Return the first k elements
        return sorted_keys[:k]

        