def max_product_pair(list):
    try:
        best_product = -1
        best_a = 0
        best_b = 0
        
        for i in range(len(list)):
            for j in range(i + 1, len(list)):
                current_product = list[i] * list[j]
                if best_product < current_product:
                    best_product = current_product
                    if list[i] <= list[j]:
                        best_a = list[i]
                        best_b = list[j]
                    else:
                        best_a = list[j]
                        best_b = list[i]
                    
        return best_a, best_b
    except TypeError:
        return "Invalid"                
        
print(-1 * -1)   