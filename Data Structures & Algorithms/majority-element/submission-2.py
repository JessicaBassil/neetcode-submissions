class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count = defaultdict(int)

        for n in nums:
            count[n] += 1

        halfLen = len(nums) // 2

        maxE, maxC = -1, -1
        for k, v in count.items():
            if v >= maxC:
                maxE = k
                maxC = v
        return maxE