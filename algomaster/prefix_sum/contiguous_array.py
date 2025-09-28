
#Chatgpt Help
def findMaxLength(nums):
    first_idx = {0: -1}
    balance = 0
    best = 0

    for i, x in enumerate(nums):
        balance += 1 if x == 1 else -1

        if balance in first_idx:
            best = max(best, i - first_idx[balance])
        else:
            first_idx[balance] = i

    return best




#1st try: O(n2)

def findMaxLength(nums):
    """
    :type nums: List[int]
    :rtype: int
    """
    
    cumsum = [0] * (len(nums)+1)
    for i in range(1, len(nums)+1):
        cumsum[i] = cumsum[i-1] + nums[i-1]

    longest_contiguious = 0
    for i in range(1, len(cumsum)-1):
        for j in range(i+1, len(cumsum)):
            ones = cumsum[j] - cumsum[i-1]
            length = (j - i + 1)
            if 2 * ones == length:
                longest_contiguious = max(longest_contiguious, length)

    return longest_contiguious

nums = [0,1,1,1,1,1,0,0,0]
print(findMaxLength(nums))
