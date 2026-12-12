class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        cs = {}
        ct = {}

        if len(s) != len(t):
            return False
        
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