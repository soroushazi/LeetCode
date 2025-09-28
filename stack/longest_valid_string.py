test_string = '()))'

def longest_valid_parentheses_mark(s: str) -> int:
    n = len(s)
    matched = [False] * n
    stack = []
    for i, ch in enumerate(s):
        if ch == '(':
            stack.append(i)
        elif ch == ')':
            if stack:
                j = stack.pop()
                matched[j] = matched[i] = True

    best = cur = 0
    for ok in matched:
        cur = cur + 1 if ok else 0
        if cur > best:
            best = cur
    return best

print(longest_valid_parentheses_mark(test_string))

# # Mine
# test_string = '()))'

# def longest_valid_string(s):
#     start_index = 0
#     finish_index = len(s)
#     positions = []
#     counter = 0
#     while True:
#         place = s[start_index: finish_index].find('()')
#         if place != -1 and start_index < finish_index:
#             counter += 1
            
#             prev_position = start_index + place - 1
#             next_position = start_index + place + 2

#             while True:
#                 if (
#                     prev_position >= 0 and next_position <= finish_index-1 and 
#                     s[prev_position] == '(' and s[next_position] == ')'):
#                     prev_position = prev_position - 1
#                     next_position = next_position + 1
#                     continue
#                 else:
#                     positions.append(f'{prev_position+1}-{next_position-1}')
#                     break
#             start_index += place + 1
#             continue
#         break

#     merged_positions = []
#     for ind in range(len(positions)):
#         start = int(positions[ind].split('-')[0])
#         end = int(positions[ind].split('-')[-1])
#         for next_ind in range(ind+1, len(positions)):
#             mid_start = int(positions[next_ind].split('-')[0])
#             if mid_start == end + 1:
#                 end = int(positions[next_ind].split('-')[-1])
#                 continue
#         merged_positions.append(f'{start}-{end}')

#     longest_strings = 0
#     for el in merged_positions:
#         el_start = int(el.split('-')[0])
#         el_end = int(el.split('-')[-1])
#         el_length = el_end - el_start + 1
#         longest_strings = max(longest_strings, el_length)

#     return longest_strings


# print(longest_valid_string(test_string))
