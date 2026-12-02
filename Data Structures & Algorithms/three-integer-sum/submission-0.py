class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # for this problem we'll do two sum method but on every single point
        nums.sort()
        out = []
        for k in range(len(nums)):
            if k > 0 and nums[k] == nums[k-1]:
                continue
            left = k + 1
            right = len(nums) - 1

            while left < right:

                nl = nums[left]
                nr = nums[right]
                nk = nums[k]
                total = nl + nr + nk

                if total == 0:
                    out.append([nl, nr, nk])
                    left += 1
                    right -= 1

                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                elif total > 0:
                    right -= 1
                else:
                    left += 1

        return out

