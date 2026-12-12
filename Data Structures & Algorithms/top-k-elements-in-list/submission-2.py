class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashset = {}

        for i in nums:
            if i in hashset:
                hashset[i] += 1
            else:
                hashset[i] = 1
            
        res = sorted(hashset, key=hashset.get, reverse=True)

        return res[:k]
