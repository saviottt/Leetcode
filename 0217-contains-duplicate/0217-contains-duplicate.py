class Solution(object):
    def containsDuplicate(self, nums):
        num1=set()
        for i in range(len(nums)):
            if nums[i] in num1:
                return True
            num1.add(nums[i])
        return False