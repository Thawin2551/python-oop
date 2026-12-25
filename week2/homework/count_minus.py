def to_int(val):
    try:
        return int(val)
    except (ValueError, TypeError):
        return None

def count_minus(text):
    try:
        num = [
            element for element in text.split() 
            if to_int(element) is not None and to_int(element) < 0
        ]
        return len(num)
    except AttributeError:
        return "Invalid"

print(count_minus("-3 abc -4.5 -7"))