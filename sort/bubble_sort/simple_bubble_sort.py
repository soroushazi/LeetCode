class Solution:
    def simple_bubble_sort(self, arr):
        is_sorted = True
        for i in range(len(arr)-1):
            for j in range(len(arr)-i-1):
                if arr[j] > arr[j+1]:
                    temp = arr[j+1]
                    arr[j+1] = arr[j]
                    arr[j] = temp
                    is_sorted = False
            if is_sorted == True:
                break
        
        return arr
                

arr = [2, 5, 3, 1, 4]
solution = Solution()
print(solution.simple_bubble_sort(arr))
