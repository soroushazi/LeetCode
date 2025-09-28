class NumArray(object):

    def __init__(self, nums):
        """
        :type nums: List[int]
        """
        self.nums = nums
        self.cumulative_sums = [0] * (len(self.nums)+1)

        for i in range(1, len(self.nums)+1):
            self.cumulative_sums[i] = self.cumulative_sums[i-1] + self.nums[i-1]


    def sumRange(self, left, right):
        """
        :type left: int
        :type right: int
        :rtype: int
        """
        return self.cumulative_sums[right+1] - self.cumulative_sums[left]
        

# [-2, 0, 3, -5, 2, -1]
# [0, 0, 0, 0, 0, 0, 0]
# [0, -2, -2, 1, -4, -2, -3]

nums = [-2, 0, 3, -5, 2, -1]


obj = NumArray(nums)

param_1 = obj.sumRange(0, 2)
param_2 = obj.sumRange(2, 5)
param_3 = obj.sumRange(0, 5)

print([param_1, param_2, param_3])

