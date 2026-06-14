def clock_in(attendance_book):
    employee_id = input("Nhập mã nhân viên: ").strip().upper()
    for record in attendance_book:
        if record["id"] == employee_id:
            print(f"[LỖI] Mã nhân viên '{employee_id}' đã tồn tại trong hệ thống")
            return

    name = input("Nhập tên nhân viên: ").strip().title()
    in_time = input("Nhập giờ vào (HH:MM): ").strip()
    attendance_book.append({
        "id": employee_id,
        "name": name,
        "times": (in_time, None)
    })
    print(f"[Thành công] Đã ghi nhận {employee_id} chấm công vào lúc {in_time}")

def clock_out(attendance_book):
    employee_id = input("Nhập mã nhân viên: ").strip().upper()

    for i in attendance_book:
        if i["id"] == employee_id:
            if i["times"][1] is not None:
                print(f"Lỗi {employee_id} đã chấm công ra lúc {i['times'][1]} rồi!\n")
                return

            out_time = input("Nhập giờ ra (HH:MM): ").strip()
            old_clock_in = i["times"][0] 
            i["times"] = (old_clock_in, out_time)  
            print(f"Thành công đã ghi nhận {employee_id} chấm công ra lúc {out_time}")
            return

    print(f"Lỗi không tìm thấy mã nhân viên {employee_id}")