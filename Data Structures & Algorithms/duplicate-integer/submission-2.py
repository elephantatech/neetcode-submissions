class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
         counter = []
         if len(nums) <= 1:
            return False

         for i in nums:
            if i in counter:
                return True
            else:
                counter.append(i)
         return False


