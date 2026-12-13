class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        hashset = {}

        for i, v in enumerate(numbers):
            r = target - v
            if r in hashset:
                return [hashset[r]+1,i+1]
            else:
                hashset[v] = i
    