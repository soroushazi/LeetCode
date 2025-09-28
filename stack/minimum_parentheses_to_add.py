test_string = ')))('

def minimum_parantheses_to_add(s):
    val_arr = []

    for ch in s:
        if ch == '(':
            val_arr.append(ch)
        
        elif ch == ')':
            if not val_arr or val_arr[-1] != '(':
                val_arr.append(')')
            else:
                val_arr.pop()

        else:
            print('Wrong symbol!')
            break
    
    return len(val_arr)    

print(minimum_parantheses_to_add(test_string))

