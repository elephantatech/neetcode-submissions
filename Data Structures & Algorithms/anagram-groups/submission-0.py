class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        anagrams = {}

        for i in strs:
            sw = str(sorted(i))
            if sw in anagrams:
                anagrams[sw].append(i)
            else:
                anagrams[sw] = [i]
        
        return [v for k, v in anagrams.items()]
        