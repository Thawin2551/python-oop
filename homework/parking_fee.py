try:
    t_in, t_out = input().split()

    # ลานจอดรถแห่งหนึ่งเปิดบริการตั้งแต่ 7:00 ถึง 23:00 
    # ให้รับเวลาเข้าและเวลาออกของรถ 1 คัน แล้วคำนวณ 
    # ระยะเวลาจอด และ ค่าบริการ

    # split with colon
    time_in_list = (t_in.split(":"))
    time_out_list = (t_out.split(":"))

    # iterate 

    time_in = [int(time) for time in time_in_list]
    time_out = [int(time) for time in time_out_list]
    
    hour_in = time_in[0]
    min_in = time_in[1]

    hour_out = time_out[0]
    min_out = time_out[1]


    hour = hour_out - hour_in
    # print(f"hour = {hour}")

    total_minutes_in= hour_in * 60 + min_in
    total_minutes_out = hour_out * 60 + min_out

    min_difference = total_minutes_out - total_minutes_in
    # print(f"min = {min_difference}")

    fee = 0
    # hour = 5
    # 3 first hr find remaind hour ?

    # remaind_hour = hour % 3
    # print()


    if ((0 <= min_out <= 59) 
        and (0 <= min_in <= 59) 
        and (420 <= total_minutes_out <= 1380) 
        and (420 <= total_minutes_in <= 1380) 
        and total_minutes_out >= total_minutes_in
        and len(time_in_list) == 2 and len(time_out_list) == 2
        ):
        
        if (hour > 6):
            fee = 200
        elif (4 <= hour <= 6):
            first_3hr_fee = 30
            remain_hour = hour - 3
            total_fee = first_3hr_fee + (remain_hour * 20)
            fee = total_fee
        elif (hour <= 3 and min_difference > 15):
            fee = 10 * hour
        elif (min_difference <= 15):
            fee = 0
            
        dur_hour, dur_min = divmod(min_difference, 60)
        print(f"Duration: {dur_hour} hr {dur_min} min\nFee: {fee} Baht")

    else:
        print("Invalid")
    
except ValueError:
    print("Invalid")
    


    


# H, T = divmod(time_out[0], time_in[0]) # quotient, remainder
# print(H, T)


# TODO: แยกชั่วโมงและนาทีของเวลาเข้า/ออก แล้วแปลงเป็นนาทีนับจาก 0:00

# TODO: ตรวจสอบความถูกต้องของข้อมูล (ถ้าไม่ถูกต้องให้แสดง Invalid)

# TODO: คำนวณระยะเวลาและค่าบริการ แล้วแสดงผล