class Solution:
    def redundantBraces(self, s):
        operators = ['-', '+', '*', '/']
        stack = []
        for c in s:
            cnt = 0
            if c != ')':
                stack.append(c)
            else:
                while stack[-1] != '(':
                    if stack.pop() in operators:
                        cnt += 1
                stack.pop()
                if cnt == 0:
                    return 1
        return 0

s = '((a+b))'
solution = Solution()
print(solution.redundantBraces(s))
