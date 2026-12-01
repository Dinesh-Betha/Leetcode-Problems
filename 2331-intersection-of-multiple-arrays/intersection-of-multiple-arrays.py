class Solution:
    def intersection(self, nums: list[list[int]]) -> list[int]:
        ans = set(nums[0])
        for i in range(1,len(nums)):
            ans &= set(nums[i])
        ans = list(ans)
        ans.sort()
        return ans
        