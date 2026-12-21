class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        #i want to keep a hashmap of unique 1 values
        mymap = dict()
        #want to slide the window and delete dup values

        #make a ptr to iterate across substring

        #if not in map then add to map
        #if in map then remove from map
        #*case here where we need to remove eveyrthing PRIOR to that as well ie in zxyz we remove z but we shoudls till start from x
        #how do we keep track of order here
        #we can use the sliding window to keep track im assuming so we move theleft ptr 

        maxlen = 0
        L = 0
        for R in range(len(s)):
            if s[R] not in mymap:
                mymap[s[R]] = 1
            else:
                while s[L] != s[R]:
                    del mymap[s[L]]
                    L += 1
                L += 1
            maxlen = max(maxlen, R-L+1)

        return maxlen

        """

1. Assigning the whole string s instead of s[R]

In your if block, mymap[s] = 1 puts the entire input string into the dictionary as a single key. Because individual characters will never match the full string key, s[R] not in mymap will always be true (unless s is 1 character long).
• Fix: Change mymap[s] = 1 to mymap[s[R]] = 1.

2. Indexing mymap with an integer L instead of the character s[L]

Inside the while loop, mymap[L] -= 1 tries to look up the index number L (e.g., 0, 1) in your dictionary, which will cause a KeyError since your keys are letters.
• Fix: Use s[L] instead of L.

3. Decrementing to 0 still leaves the key in mymap

If you do mymap[s[L]] -= 1, the key stays in the dictionary with a value of 0 (e.g., {'z': 0}). Later, s[R] not in mymap checks if the key exists, not if its value is greater than zero—so 'z' will still be treated as present in your window.
• Fix: Remove the key completely using del mymap[s[L]] (or mymap.pop(s[L])).

4. Stopping one step too early in the else block

When your while s[L] != s[R]: loop finishes, s[L] is now pointing directly at the duplicate character. If you don't advance L one more time past that duplicate, your window still contains both copies of the character.
• Fix: After the while loop ends, increment L += 1 (and since s[R] is staying in the window as the new right edge, you can leave its count at 1).

        """