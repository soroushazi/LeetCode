# 2nd Try
def mySqrt(x):
    left = 0 
    right = x

    while left <= right:
        mid = (left + right) // 2
        if (mid*mid - x) <= 0 and (((mid+1)*(mid+1)) - x) > 0:
            return mid
        
        if mid * mid > x:
            right = mid - 1
        else:
            left = mid + 1
        

x = 120
print(mySqrt(x))



# # 1st Try
# def mySqrt(x):
#     for i in range(0, x+1):
#         poss_sqrt = i * i
#         if x - poss_sqrt == 0:
#             return i
#         elif x - poss_sqrt < 0:
#             return i - 1


# x = 0
# print(mySqrt(x))
