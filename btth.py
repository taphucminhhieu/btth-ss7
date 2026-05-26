full_name = ""
birth_date = ""

raw_input = 'nGuyen vaN aN ; 2004'
while True:
    print("\n--- HỆ THỐNG QUẢN LÝ TỔNG HỢP ---")
    print("1. Hiển thị chuỗi dữ liệu gốc (Thành viên)")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình ")
    print("=====================================")
    status = int(input("Nhập lựa chọn của bạn(1-4): "))

    match status: 
        case 1: 
            print(raw_input)
        case 2: 
# Bóc tách Họ tên và Năm sinh từ chuỗi gốc (phân tách bởi dấu ;).
# Loại bỏ khoảng trắng thừa, đưa tên về dạng viết hoa chữ cái đầu từng từ (Title Case).
            data_revert = raw_input.strip().split(";")

            full_name = data_revert[0].strip().title()
            birth_date = data_revert[1].strip()
            age = 2026 - int(birth_date)

            print("[KẾT QUẢ CHUẨN HOÁ DỮ LIỆU]:")
            print(f"-Họ và tên : {full_name}")
            print(f"Tuổi hiện tại: {age}")
            print(f"Ngày tháng năm sinh: {birth_date}")
        case 3: 
            handle_str = full_name.split()
            first_name= handle_str[0]
            middle_name = handle_str[1]
            last_name = handle_str[2]

            email = first_name[0:1].lower() + middle_name[0].lower() + last_name.lower() + "@company.com"

            Code = last_name.upper() + birth_date[2:]

            print("THE THANH VIEN MOI")
            print("Ho va ten: ", full_name)
            print(f"Ma ID: {Code}")
            print(f"Email: {email}")
        case 4: 
            print('thoats chuongw trinhf ')
            break
        case _:
            print('Lựa chọn không hợp lệ, vui lòng nhập lại')



    


