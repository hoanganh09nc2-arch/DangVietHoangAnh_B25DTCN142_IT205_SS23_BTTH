from tabulate import tabulate

def display_records(attendance_book):
    rows = []
    for record in attendance_book:
        clock_in, clock_out = record["times"]
        if clock_out is not None:
            display_out = clock_out 
        else:
            display_out = "[Đang làm việc]"
        rows.append([record["id"], record["name"], clock_in, display_out])

    headers = ["Mã NV", "Tên Nhân Viên", "Giờ Vào", "Giờ Ra"]
    print("--- BẢNG CHẤM CÔNG ---")
    print(tabulate(rows, headers=headers, tablefmt="github"))