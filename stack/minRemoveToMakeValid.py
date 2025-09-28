class Solution:
    def minRemoveToMakeValid(self, s):
        add = 0 # number of (
        res = []
        for c in s:
            if c == '(':
                res.append(c)
                add += 1
            elif c == ')':
                if add:
                    add -= 1
                    res.append(c)
            else:
                res.append(c)

        final_res = ''
        for c in reversed(res):
            if c == '(' and add:
                add -= 1
                continue
            final_res += c

        return ''.join(reversed(final_res))
                    
s = "())(()"
solution = Solution()
print(solution.minRemoveToMakeValid(s))

