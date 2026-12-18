nums = ["odd" if num % 2 != 0 else num for num in range(0, 10) ]
print(nums)

fruits = ["apple", "banana", "cherry"]

upper_list = [text.upper() for text in fruits]
print(upper_list)

newlist = ["three" if e == 3 else e for e in range(0, 10)]
print(newlist)

score = [66, 67, 1, 2, 3, 4]

new_score = [e + 10 for e in score if e >= 5]
print(new_score)

matrix = [
    [1,2,3,4], 
    [5,6,7,8]
]
transpose = [[row[i] for row in matrix] for i in range(3)]
print(transpose)