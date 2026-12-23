class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count = 0
        elt = nums[0]

        for n in nums:
            if elt == n:
                count += 1
            else:
                if count == 1:
                    elt = n
                else:
                    count -=1
        return elt