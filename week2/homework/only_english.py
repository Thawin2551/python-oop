def only_english(text):
    try:
        list = [
                letter for letter in text 
                if ('A' <= letter <= 'Z' or 'a' <= letter <= 'z')
        ]
        
        return "".join(list)
    except TypeError:
        return "Invalid"

print(only_english("สวัสดีPython3"))
print(only_english("Hello, World!"))
print(only_english(None))