try:
    num1, num2 = input().split()

    num1 = int(num1)
    num2 = int(num2)

    if num1 > num2:
        num1, num2 = num2, num1

    nums = [
            num for num in range(num1, num2 + 1) 
            if (num % 7 == 0 or "7" in str(num))
            and num % 5 != 0 
    ]

    total = len(nums)
    
    if total != 0:
        answer = ",".join(str(num) for num in nums)
        print(f"{answer}")
    else:
        print("None")
    print(f"Total: {total}")
    
except ValueError:
    print("Invalid")
    print(f"Total: {total}")