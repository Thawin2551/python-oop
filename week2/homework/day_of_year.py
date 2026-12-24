def is_leap(year):
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        return True
    return False
    
# day_of_year(1, 3, 2024) → 61
# day_of_year(31, 12, 2023) → 365 
    
def day_of_year(day, month, year):
    
    # init total-day
    total_day = 0
    
    # default leap day
    leap_day = 28
    
    # call leap year function and overwrite value if it true
    if is_leap(year):
        leap_day = 29
        
    # loop until input month
    for month in range(1, month):
        if month == 1 or month == 3 or month == 5 or month == 7 or month == 8 or month == 10 or month == 12:
            total_day += 31
        elif month == 2:
            total_day += leap_day
        else:
            total_day += 30
    
    # add the day in the month from user
    total_day += day

    # return total day
    return total_day

print(day_of_year(1, 3, 2024))