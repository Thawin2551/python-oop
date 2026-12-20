try:

    def is_palindrome(num: int):
        num = str(num) # convert to string to reversed
        return num == num[::-1]

    num1, num2 = input().split()

    num1 = int(num1)
    num2 = int(num2)

    best = -1 # default value
    best_x = 0
    best_y = 0

    isFound = 0

    for x in range(num1, num2 + 1):
        for y in range(num1, num2 + 1):
            current_palindrome = x * y
            if current_palindrome > best \
            and is_palindrome(current_palindrome):
                isFound = 1
                best = current_palindrome
                best_x = x
                best_y = y
                
    if isFound:
        print(f"{best} = {best_x} x {best_y}")
    else:
        print("None")
        
except ValueError:
    print("Invalid")

            