from datetime import datetime

def evaluate_flex_time(attendance_book):
    print("--- KẾT QUẢ ĐÁNH GIÁ VI PHẠM ---")

    for record in attendance_book:
        employee_id = record["id"]
        employee_name = record["name"]
        clock_in_str = record["times"][0]
        clock_out_str = record["times"][1]

        if clock_out_str is None:
            print(employee_id + "-" + employee_name + ": Chưa chấm công ra, bỏ qua.")
            continue

        clock_in = datetime.strptime(clock_in_str, "%H:%M")
        clock_out = datetime.strptime(clock_out_str, "%H:%M")
        latest_allowed = datetime.strptime("10:00", "%H:%M")

        time_difference = clock_out - clock_in
        worked_hours = time_difference.seconds / 3600

        if clock_in > latest_allowed:
            print(employee_id + "-" + employee_name + ": Vi phạm - Đến muộn quá 90 phút.")
        elif worked_hours < 9:
            print(employee_id + "-" + employee_name + ": Vi phạm - Về sớm, chưa đủ 9 tiếng.")
        else:
            print(employee_id + "-" + employee_name + ": Hợp lệ - Hoàn thành ca làm việc.")
