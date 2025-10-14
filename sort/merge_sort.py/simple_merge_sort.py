class Solution:
    def simple_merge_sort(self, arr):
        for i in range(len(arr)):
            the_arr = arr
            while len(the_arr) > 1:
                the_arr = the_arr[:len(the_arr)/2]


arr = [5, 3, 6, 2, 4, 1]
solution = Solution()
print(solution.simple_merge_sort(arr))
