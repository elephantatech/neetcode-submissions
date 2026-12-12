class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False
        
        cs = {}
        ct = {}

        for i in range(len(s)):
            if cs.get(s[i]):
                cs[s[i]] += 1
            else:
                cs[s[i]] = 1
            
            if ct.get(t[i]):
                ct[t[i]] += 1
            else:
                ct[t[i]] = 1
            

        if cs == ct:
            return True
        else:
            return False