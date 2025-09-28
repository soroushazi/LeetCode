class Solution:
    def isValid(self, data):
        parnetheses = {')': '(', ']': '[', '}': '{'}
        val_arr = []
        for el in data:
            if el in parnetheses.values():
                val_arr.append(el)
            elif el in parnetheses:
                if not val_arr or parnetheses[el] != val_arr.pop():
                    return False
            else:
                return False
                    
        return not val_arr

input = '(({)}'

solution = Solution()
print(solution.isValid(input))
