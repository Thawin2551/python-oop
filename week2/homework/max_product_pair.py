def max_product_pair(list):
    try:
        best_product = -1
        best_pair = None
        
        # is_many_max_product = 0

        for i in range(len(list)):
            for j in range(i + 1, len(list)):
                current_product = list[i] * list[j]
                
                a = min(list[i], list[j])
                b = max(list[i], list[j])
                
                if best_product < current_product:
                    best_product = current_product
                    best_pair = (a, b)
                        
                    # append into list to check if a is equal whether not

                elif current_product == best_product:
                    if (a, b) < best_pair:
                        best_pair = (a, b) 
                    
        return best_pair
    
    except TypeError:
        return "Invalid"                
        
print(-1 * -1)   