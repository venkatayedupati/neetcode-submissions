class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()

        for i, n in enumerate(nums):
            if i > 0 and n == nums[i - 1]: # this should not be the first element and current value == previous value 
                continue
            
            l, r = i + 1, len(nums) - 1 # here initial value skipped so here taking i + 1 
            while l < r:
                threeSum = n + nums[l] + nums[r]
                if threeSum > 0:
                    r -= 1
                elif threeSum < 0:
                    l += 1
                else: 
                    res.append([n, nums[l], nums[r]]) # add to the res value
                    l += 1
                    while nums[l] == nums[l - 1] and l < r: # next value and current value equal l += 1
                        l += 1
        return res    
        