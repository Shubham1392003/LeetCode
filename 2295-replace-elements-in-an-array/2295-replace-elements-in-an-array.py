class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos = {}

        for i, num in enumerate(nums):
            pos[num] = i

        for old, new in operations:
            i = pos[old]

            nums[i] = new

            pos[new] = i
            del pos[old]

        return nums