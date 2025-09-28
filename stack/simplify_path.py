
class Solution(object):
    def simplifyPath(self, path):
        """
        :type path: str
        :rtype: str
        """

        stack = []
        for el in path.split('/'):
            if el == '.':
                pass
            elif el == '..':
                if stack:
                    stack.pop()
            elif el != '':
                stack.append(el)

        return f'/{('/').join(stack)}'
    
test = '/.../a/../b/c/../d/./'
solution = Solution()
print(solution.simplifyPath(test))

