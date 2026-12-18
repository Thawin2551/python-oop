n = input().strip().upper()

if 'A' <= n <= 'Z' and len(n) == 1:
    row = ord(n) - ord('A') + 1

    # Upper half
    for i in range(row):
        char = chr(ord('A') + i)  # ASCII 65 is 'A'
        spaces = " " * (row - i - 1)
        
        if i == 0:
            print(spaces + char)
        else:
            inner_spaces = " " * (2 * i - 1)
            print(spaces + char + inner_spaces + char)
        
    # Lower half
    for i in range(row - 2, -1, -1):
        char = chr(ord('A') + i)  # ASCII 65 is 'A'
        spaces = " " * (row - i - 1)
        
        if i == 0:
            print(spaces + char)
        else:
            inner_spaces = " " * (2 * i - 1)
            print(spaces + char + inner_spaces + char)
else:
    print("Invalid")