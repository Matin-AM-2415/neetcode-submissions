class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s = "".join(sorted(s))
        t = "".join(sorted(t))
        mySet = set()
        mySet.add(s)
        mySet.add(t)

        return len(mySet) == 1