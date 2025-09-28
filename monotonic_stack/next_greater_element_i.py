nums1 = [2, 4]
nums2 = [2, 1, 4, 3]


def nextGreaterElement(nums1, nums2):
    next_greater = {}
    stack = []

    for v in nums2:
        while stack and v > stack[-1]:
            next_greater[stack.pop()] = v
        stack.append(v)

    while stack:
        next_greater[stack.pop()] = -1

    return [next_greater[x] for x in nums1]


print(nextGreaterElement(nums1, nums2))


# 1st Try => O(n3) => can use dict to make it O(n2)

# def nextGreaterElement(nums1, nums2):
#     next_greaters = []
#     for ind_nums1 in range(len(nums1)):
#         greater_found = False
#         el_nums1 = nums1[ind_nums1]

#         for ind_nums2 in range(len(nums2)):
#             el_nums2 = nums2[ind_nums2]

#             if el_nums1 == el_nums2:
#                 for g_ind_nums2 in range(len(nums2[ind_nums2:])):
#                     g_el_nums2 = nums2[g_ind_nums2]
#                     if g_el_nums2 > el_nums2:
#                         greater_found = True
#                         next_greaters.append(g_el_nums2)
#                         break
#                 if greater_found:
#                     break
#                 next_greaters.append(-1)
#                 break

#     return next_greaters