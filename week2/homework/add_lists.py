def add_lists(x, y):
    diff_length = abs(len(y) - len(x))

    if len(x) < len(y):
        x = x + [0] * diff_length
    else:    
        y = y + [0] * diff_length
    
    answer_list = [
        num1 + num2 for num1, num2 in zip(x, y) 
    ]
    return answer_list
    
print(add_lists([1, 2, 3], [4, 5, 6]))
