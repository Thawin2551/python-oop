def count_chars(words, chars):
    try:
        # convert all input to lower to ignore lower and upper
        count_list = [sum(1 for char in word if char.lower() in chars.lower()) for word in words]
        return count_list
    except AttributeError:
        return "Invalid"