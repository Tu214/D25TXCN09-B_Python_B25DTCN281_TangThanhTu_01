
# CÁC HÀM PHỤ TRỢ (HELPER FUNCTIONS)

def clean_spaces(text):
    """Chuẩn hóa chuỗi văn bản (Xóa khoảng trắng thừa đầu, cuối và giữa các từ)."""
    return " ".join(text.strip().split())


def calculate_rank(avg_score):
    """Phân loại học lực dựa vào điểm trung bình."""
    if avg_score < 5.0:
        return "Yeu"
    elif avg_score < 7.0:
        return "Trung Binh"
    elif avg_score < 8.0:
        return "Kha"
    else:
        return "Gioi"


def find_student_index(student_list, student_id):
    """Tìm vị trí sinh viên trong danh sách theo Mã SV (Không phân biệt hoa thường)."""
    cleaned_id = student_id.strip().upper()
    for index, student in enumerate(student_list):
        if student["id"].upper() == cleaned_id:
            return index
    return -1


def print_table_header():
    """In tiêu đề bảng chuẩn hóa giao diện trực quan."""
    print(f"\n{'| Mã SV':<10} | {'Họ và Tên':<20} | {'Toán':<6} | {'Lý':<6} | {'Hóa':<6} | {'Điểm TB':<8} | {'Xếp Loại':<10} |")
    print("-" * 75)


def print_student_row(s):
    """In một dòng thông tin sinh viên tương ứng."""
    print(f"| {s['id']:<8} | {s['ten']:<20} | {s['diem_toan']:<6.1f} | {s['diem_ly']:<6.1f} | {s['diem_hoa']:<6.1f} | {s['diem_tb']:<8.2f} | {s['xep_loai']:<10} |")


# CÁC HÀM NGHIỆP VỤ CHÍNH THEO MENU

def display_students(student_list):
    """Chức năng 1: Hiển thị danh sách sinh viên dưới dạng bảng ngay ngắn."""
    print("\n--- DANH SÁCH SINH VIÊN ĐANG QUẢN LÝ ---")
    if not student_list:
        print("Hệ thống hiện chưa có dữ liệu sinh viên nào.")
        return

    print_table_header()
    for student in student_list:
        print_student_row(student)
    print("-" * 75)


def add_student(student_list):
    """Chức năng 2: Thêm mới sinh viên và tự động tính điểm TB, xếp loại."""
    print("\n--- THÊM MỚI SINH VIÊN ---")
    
    raw_id = input("Nhập Mã SV: ").strip()
    if not raw_id:
        print("Lỗi: Mã SV không được để trống!")
        return
    final_id = raw_id.upper()
    
    if find_student_index(student_list, final_id) != -1:
        print(f"Lỗi: Mã SV [{final_id}] đã tồn tại trong hệ thống!")
        return

    raw_name = input("Nhập Họ và Tên sinh viên: ")
    if not raw_name.strip():
        print("Lỗi: Tên sinh viên không được để trống!")
        return
    final_name = clean_spaces(raw_name).title()

    try:
        math = float(input("Nhập điểm Toán: "))
        physics = float(input("Nhập điểm Lý: "))
        chemistry = float(input("Nhập điểm Hóa: "))
        
        if not (0 <= math <= 10 and 0 <= physics <= 10 and 0 <= chemistry <= 10):
            print("Lỗi: Điểm số phải nằm trong khoảng từ 0 đến 10!")
            return
    except ValueError:
        print("Lỗi: Điểm số nhập vào bắt buộc phải là số!")
        return

    avg_score = (math + physics + chemistry) / 3
    avg_score = int(avg_score * 100 + 0.5) / 100  
    rank = calculate_rank(avg_score)

    new_student = {
        "id": final_id,
        "ten": final_name,
        "diem_toan": math,
        "diem_ly": physics,
        "diem_hoa": chemistry,
        "diem_tb": avg_score,
        "xep_loai": rank
    }
    
    student_list.append(new_student)
    print(f"Thành công: Đã thêm mới sinh viên [{final_name}] vào hệ thống!")


def update_student(student_list):
    """Chức năng 3: Cập nhật điểm số mới theo Mã SV được tìm thấy."""
    print("\n--- CẬP NHẬT THÔNG TIN SINH VIÊN ---")
    search_id = input("Nhập Mã SV cần cập nhật dữ liệu: ").strip()
    
    index = find_student_index(student_list, search_id)
    if index == -1:
        print(f"Lỗi: Không tìm thấy sinh viên nào mang mã [{search_id.upper()}]!")
        return

    student = student_list[index]
    print(f"Tìm thấy sinh viên: {student['ten']} (Điểm TB hiện tại: {student['diem_tb']})")
    print("Vui lòng nhập lại điểm số mới:")

    try:
        new_math = float(input("Nhập điểm Toán mới: "))
        new_physics = float(input("Nhập điểm Lý mới: "))
        new_chemistry = float(input("Nhập điểm Hóa mới: "))
        
        if not (0 <= new_math <= 10 and 0 <= new_physics <= 10 and 0 <= new_chemistry <= 10):
            print("Lỗi: Điểm số mới phải hợp lệ trong khoảng 0-10!")
            return
    except ValueError:
        print("Lỗi: Dữ liệu nhập vào phải là số!")
        return

    student["diem_toan"] = new_math
    student["diem_ly"] = new_physics
    student["diem_hoa"] = new_chemistry
    
    raw_avg = (new_math + new_physics + new_chemistry) / 3
    student["diem_tb"] = int(raw_avg * 100 + 0.5) / 100
    student["xep_loai"] = calculate_rank(student["diem_tb"])

    print(f"Thành công: Đã cập nhật hồ sơ điểm của sinh viên [{student['ten']}]!")


def delete_student(student_list):
    """Chức năng 4: Xóa sinh viên khỏi mảng dựa trên Mã SV."""
    print("\n--- XÓA HỒ SƠ SINH VIÊN ---")
    search_id = input("Nhập Mã SV cần xóa: ").strip()
    
    index = find_student_index(student_list, search_id)
    if index == -1:
        print(f"Lỗi: Không tìm thấy sinh viên nào mang mã [{search_id.upper()}]!")
        return

    student = student_list[index]
    confirm = input(f"Bạn có chắc muốn xóa sinh viên [{student['ten']}]? (Y/N): ").strip().upper()
    
    if confirm == "Y":
        student_list.pop(index)
        print("Thành công: Đã loại bỏ sinh viên khỏi hệ thống!")
    else:
        print("Hủy bỏ: Tác vụ xóa đã được hủy.")


def search_student(student_list):
    """Chức năng 5: Tìm kiếm sinh viên theo Tên hoặc Mã SV sử dụng toán tử 'in'."""
    print("\n--- TÌM KIẾM SINH VIÊN ---")
    keyword = input("Nhập Mã SV hoặc Tên cần tìm kiếm: ").strip().lower()
    
    if not keyword:
        print("Lỗi: Từ khóa tìm kiếm không được phép để trống!")
        return

    results = [
        s for s in student_list 
        if keyword in s["id"].lower() or keyword in s["ten"].lower()
    ]

    if not results:
        print(f"Kết quả: Không tìm thấy sinh viên nào khớp với từ khóa '{keyword}'.")
    else:
        print(f"Tìm thấy {len(results)} kết quả thỏa mãn điều kiện:")
        print_table_header()
        for student in results:
            print_student_row(student)
        print("-" * 75)


def sort_students(student_list):
    """Chức năng 6: Sắp xếp danh sách sử dụng hàm sorted() và lambda."""
    print("\n--- SẮP XẾP DANH SÁCH SINH VIÊN ---")
    print("1. Sắp xếp theo Điểm TB giảm dần")
    print("2. Sắp xếp theo Tên tăng dần (A-Z)")
    choice = input("Chọn kiểu sắp xếp (1-2): ").strip()

    if choice == "1":
        sorted_list = sorted(student_list, key=lambda x: x["diem_tb"], reverse=True)
        print("\n=> DANH SÁCH SAU KHI SẮP XẾP THEO ĐIỂM TB GIẢM DẦN:")
    elif choice == "2":
        sorted_list = sorted(student_list, key=lambda x: x["ten"])
        print("\n=> DANH SÁCH SAU KHI SẮP XẾP THEO TÊN TĂNG DẦN (A-Z):")
    else:
        print("Lỗi: Lựa chọn kiểu sắp xếp không hợp lệ!")
        return

    print_table_header()
    for student in sorted_list:
        print_student_row(student)
    print("-" * 75)


def statistics_by_rank(student_list):
    """Chức năng 7: Thống kê số lượng sinh viên theo từng loại học lực."""
    print("\n--- THỐNG KÊ HỌC LỰC SINH VIÊN ---")
    
    stats = {"Gioi": 0, "Kha": 0, "Trung Binh": 0, "Yeu": 0}
    for student in student_list:
        rank = student["xep_loai"]
        if rank in stats:
            stats[rank] += 1

    print(f"Loại Giỏi      : {stats['Gioi']} sinh viên")
    print(f"Loại Khá       : {stats['Kha']} sinh viên")
    print(f"Loại Trung Bình: {stats['Trung Binh']} sinh viên")
    print(f"Loại Yếu       : {stats['Yeu']} sinh viên")


def min_max_statistics(student_list):
    """Chức năng 8: Liệt kê sinh viên có điểm TB cao nhất và thấp nhất."""
    print("\n--- SINH VIÊN CÓ ĐIỂM TB CAO NHẤT / THẤP NHẤT ---")
    if not student_list:
        print("Hệ thống chưa có dữ liệu để thực hiện thống kê.")
        return

    max_score = max(s["diem_tb"] for s in student_list)
    min_score = min(s["diem_tb"] for s in student_list)

    highest_students = [s for s in student_list if s["diem_tb"] == max_score]
    lowest_students = [s for s in student_list if s["diem_tb"] == min_score]

    print(f"\nDANH SÁCH SINH VIÊN CÓ ĐIỂM TB CAO NHẤT ({max_score:.2f}):")
    print_table_header()
    for s in highest_students:
        print_student_row(s)
    print("-" * 75)

    print(f"\nDANH SÁCH SINH VIÊN CÓ ĐIỂM TB THẤP NHẤT ({min_score:.2f}):")
    print_table_header()
    for s in lowest_students:
        print_student_row(s)
    print("-" * 75)

# ĐIỀU HƯỚNG CHƯƠNG TRÌNH CHÍNH (MAIN CLI FLOW)

def main():
    """Vòng lặp menu CLI chính điều phối luồng chạy chương trình."""
    students = [
        {
            "id": "SV001",
            "ten": "Nguyen Van A",
            "diem_toan": 8.5,
            "diem_ly": 7.0,
            "diem_hoa": 9.0,
            "diem_tb": 8.17,
            "xep_loai": "Gioi"
        },
        {
            "id": "SV002",
            "ten": "Tran Thi B",
            "diem_toan": 6.5,
            "diem_ly": 5.5,
            "diem_hoa": 6.0,
            "diem_tb": 6.0,
            "xep_loai": "Trung Binh"
        }
    ]

    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ SINH VIÊN PTIT =====")
        print("1. Hiển thị danh sách sinh viên")
        print("2. Thêm mới sinh viên")
        print("3. Cập nhật thông tin sinh viên")
        print("4. Xóa sinh viên")
        print("5. Tìm kiếm sinh viên")
        print("6. Sắp xếp danh sách sinh viên")
        print("7. Thống kê số lượng theo học lực")
        print("8. Liệt kê sinh viên có điểm TB cao nhất / thấp nhất")
        print("9. Thoát chương trình")
        print("===========================================")
        
        choice = input("Nhập lựa chọn của bạn (1-9): ").strip()
        
        if choice == "1":
            display_students(students)
        elif choice == "2":
            add_student(students)
        elif choice == "3":
            update_student(students)
        elif choice == "4":
            delete_student(students)
        elif choice == "5":
            search_student(students)
        elif choice == "6":
            sort_students(students)
        elif choice == "7":
            statistics_by_rank(students)
        elif choice == "8":
            min_max_statistics(students)
        elif choice == "9":
            print("\nCảm ơn bạn đã sử dụng hệ thống. Chúc bạn làm bài tốt! [Thoát]")
            break
        else:
            print("\nLựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 9!")


if __name__ == "__main__":
    main()