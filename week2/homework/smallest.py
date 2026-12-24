def min_number(text):
    try:
        if text != None:
            num = sorted(text.strip(",").split()) # split number
            
            # first digit is 0
            if num[0] == "0":
                for i in range(len(num)):
                    # to sort to the smallest number
                    if num[i] != "0":
                        # swap digit
                        num[0], num[i] = num[i], num[0]
                        break
            return int("".join(num))
        else:
            return "Invalid"
    except (AttributeError, ValueError, TypeError):
        return "Invalid"

print(repr(min_number("1,2,3,5")))
# 0 0 1 3 8 9
# 0 1 0 3 8 9