def is_leap(year):
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        return True
    return False

def is_valid_day(day, month, year):
    if month in (4, 6, 9, 11):
        max_days = 30
    elif month == 2:
        max_days = 29 if is_leap(year) else 28 
    else:
        max_days = 31

    if day <= max_days:
        return True
    return False

def day_of_year(day, month, year):
    
    total_day = 0
    leap_day = 28
    
    if is_leap(year):
        leap_day = 29
        
    for month in range(1, month):
        if month == 1 or month == 3 \
        or month == 5 or month == 7 or month == 8 or month == 10 or month == 12:
            total_day += 31
        elif month == 2:
            total_day += leap_day
        else:
            total_day += 30     
    
    total_day += day

    # return total day
    return total_day

def day_in_year(year):
    if is_leap(year):
        return 366 # 29feb
    else:
        return 365 # 28feb

def date_diff(date1, date2):
    
    try:
        date_one = date1.split("-")
        date_two = date2.split("-")
        
        int_date_one = [int(e) for e in date_one]
        int_date_two = [int(e) for e in date_two]
        
        if len(int_date_one) == 3 and len(int_date_two) == 3:
            day_1, month_1, year_1 = int_date_one[0], int_date_one[1], int_date_one[2]
            day_2, month_2, year_2 = int_date_two[0], int_date_two[1], int_date_two[2]
            
            if 1 <= month_1 <= 12 and 1 <= month_2 <= 12 \
            and year_1 >= 1 and year_2 >= 1 \
            and day_1 > 0 and day_2 > 0 \
            and year_1 <= year_2:

                if is_valid_day(day_1, month_1, year_1) and is_valid_day(day_2, month_2, year_2):
                                
                # total day in year 1 and year 2
                    total_day1 = day_of_year(day_1, month_1, year_1)
                    total_day2 = day_of_year(day_2, month_2, year_2)
                    
                    if total_day1 <= total_day2:

                    # init diff_day
                        diff_day = 0
                        
                        # if year is equal
                        if year_1 == year_2:
                            diff_day = total_day2 - total_day1 + 1 
                        else:
                            diff_day += day_in_year(year_1) - total_day1 # remaining day in year1
                            
                            for year in range(year_1 + 1, year_2):
                                diff_day += day_in_year(year)
                            diff_day += total_day2 + 1
                            
                        return diff_day
            return -1
        else:
            return -1
    except (ValueError, AttributeError):
        return -1