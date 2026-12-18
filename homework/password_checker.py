pw = input()

# ข้อความของกฎแต่ละข้อ เรียงตามลำดับที่ต้องตรวจ
MESSAGES = [
    'too short',
    'missing uppercase',
    'missing lowercase',
    'missing digit',
    'missing special character',
    'contains space',
    'has 3 repeated characters',
]

# ผ่านทุกข้อ → Strong
# ไม่ผ่าน 1–2 ข้อ → Medium
# ไม่ผ่าน 3 ข้อขึ้นไป → Weak

# TODO: นับ upper, lower, digit, special

# TODO: ตรวจกฎทั้ง 7 ข้อ เก็บข้อความของข้อที่ไม่ผ่านไว้ใน list

# TODO: แสดงผลตามรูปแบบ

upper_count = sum(letter.isupper() for letter in pw)
lower_count = sum(letter.islower() for letter in pw)
digit_sum = sum(letter.isnumeric() for letter in pw)
special = sum(not letter.isalnum() and not letter.isspace() for letter in pw)

check_list_warning = []

checked = 7

if len(pw) < 8: 
    checked -= 1 
    check_list_warning.append(MESSAGES[0])

if upper_count == 0: 
    checked -= 1
    check_list_warning.append(MESSAGES[1])
        
if lower_count == 0: 
    checked -= 1
    check_list_warning.append(MESSAGES[2])
    
if digit_sum == 0: 
    checked -= 1
    check_list_warning.append(MESSAGES[3])
    
if " " in pw: 
    checked -= 1
    check_list_warning.append(MESSAGES[5])
        
if special == 0:
    checked -= 1
    check_list_warning.append(MESSAGES[4])

for i in range(len(pw) - 2):
    if pw[i] == pw[i+1] == pw[i+2]:
        checked -= 1
        check_list_warning.append(MESSAGES[6])
        break
    
print(f"Upper: {upper_count}, ", end="")
print(f"Lower: {lower_count}, ", end="")
print(f"Digit: {digit_sum}, ", end="")
print(f"Special: {special}")

if checked >= 7:
    print("Strength: Strong")
elif 5 <= checked < 7:
    print("Strength: Medium")
else:
    print("Strength: Weak")

# print(check_list_warning)

for text in check_list_warning:
    print(f"- {text}")