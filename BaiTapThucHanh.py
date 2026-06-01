raw_input = "   nGuyen vaN aN  ;  2004   "

YEAR = 2026

while True:
    print("\n===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")
    print("=====================================")
    choice = input("Nhập lựa chọn của bạn (1-4): ")

    match choice:
        case "1":
            print("\n--- Dữ liệu gốc ---")
            print(raw_input)

        case "2":
            parts     = raw_input.split(";")
            full_name = parts[0].strip().title()
            year      = int(parts[1].strip())
            age       = YEAR - year

            print("\n--- Thông tin thành viên ---")
            print(f"  Họ tên : {full_name}")
            print(f"  Tuổi   : {age}")

        case "3":
            parts      = raw_input.split(";")
            name_parts = parts[0].strip().split()
            year       = parts[1].strip()

            ho        = name_parts[0]
            ten_dem   = name_parts[1] if len(name_parts) >= 3 else ""
            ten_chinh = name_parts[-1]

            email = (ho[0] + (ten_dem[0] if ten_dem else "") + ten_chinh).lower() + "@company.com"
            ma_id = ten_chinh.upper() + year[-2:]

            W = 34
            SEP = "+" + "-" * W + "+"

            print(f"\n{SEP}")
            print(f"|{'THẺ THÀNH VIÊN':^{W}}|")
            print(SEP)
            print(f"|  {'Họ tên':<10}: {parts[0].strip().title():<{W - 15}}|")
            print(f"|  {'Năm sinh':<10}: {year:<{W - 15}}|")
            print(f"|  {'Mã ID':<10}: {ma_id:<{W - 15}}|")
            print(f"|  {'Email':<10}: {email:<{W - 15}}|")
            print(f"{SEP}")

        case "4":
            print("\nTạm biệt! Hẹn gặp lại.")
            break

        case _:
            print("\nLựa chọn không hợp lệ, vui lòng nhập lại!")