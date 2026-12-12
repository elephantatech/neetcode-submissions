class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        max = 0
        curr = 0
        for i in nums:
            if i == 0:
                if curr > max:
                    max = curr
                curr = 0
            else:
                curr += 1
        
        if curr > max:
            max = curr

        return max