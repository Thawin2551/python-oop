def delete_minus(x):
    try:
        new_list = [
            sublist for sublist in 
            ([element for element in sublist if element >= 0] for sublist in x) 
            if sublist # default of empty list IS FALSE
        ]
        # [element for element in sublist if element >= 0] for sublist in x
            # filter element in sublist greater or equal than 0 then append to outer
        return new_list
    except TypeError:
        return "Need 2D List" 
    
print(delete_minus([[], [], []]))    
        # try:
    #     # if element   new_list = []
    #     # sublist in main list
    #     for sublist in x:
    #         clean_sublist = []
    #         # element in sublist < 0
    #   in sublist
    #         for element in sublist:
    #             if element >= 0:
    #                 clean_sublist.append(element)
    #         if len(clean_sublist) > 0:
    #             new_list.append(clean_sublist)
    #     return new_list
    # except TypeError:
    #     return "Need 2D List" 