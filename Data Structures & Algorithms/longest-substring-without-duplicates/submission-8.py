class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        #sliding window pattern bucket sort
        buckets = [[] for _ in range(len(s))]
        myset = set()
        longest = 0
        L = 0
        for R in range(len(s)):
            if s[R] in myset:
                while s[L] != s[R]: 
                    myset.remove(s[L])
                    L += 1
                myset.remove(s[L])
                L += 1
            myset.add(s[R])
            longest = max(longest, R-L+1)
            #print(myset)
            #print(longest)
        return longest
