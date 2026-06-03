def validate_score(score_str: str) -> float or None:
    try:
        score = float(score_str)
        if 0.0 <= score <= 10.0:
            return score
        return None
    except ValueError:
        return None

def find_student_by_id(book: list, student_id: str) -> dict or None:
    for student in book:
        if student["id"] == student_id:
            return student
    return None

def input_score_safe(subject_name: str) -> float:
    while True:
        score_input = input(f"Nhập điểm {subject_name}: ").strip()
        validated_value = validate_score(score_input)
        if validated_value is not None:
            return validated_value
        print("[Lỗi]: Điểm số không hợp lệ! Phải là số thực từ 0.0 đến 10.0.")

def display_grades(book: list) -> None:
    print("\n--- BẢNG ĐIỂM HỌC SINH ---")
    if not book:
        print("Danh sách học viên hiện đang trống.")
        return
        
    print(f"{'Mã SV':<6} | {'Tên Học Sinh':<20} | {'Điểm Toán':<9} | {'Điểm Anh':<8} | ĐTB")
    print("-" * 65)
    
    for student in book:
        math_score = student["info"][0]
        english_score = student["info"][1]
        average_score = (math_score + english_score) / 2
        print(f"{student['id']:<6} | {student['name']:<20} | {math_score:<9.1f} | {english_score:<8.1f} | {average_score:.2f}")
    print("-" * 65)

def add_student(book: list) -> None:
    print("\n--- THÊM HỒ SƠ HỌC SINH MỚI ---")
    while True:
        student_id = input("Nhập mã học sinh mới: ").strip().upper()
        if student_id == "":
            print("[Lỗi]: Mã học sinh không được phép để trống!")
            continue
            
        if find_student_by_id(book, student_id) is not None:
            print(f"Lỗi: Mã học sinh {student_id} đã tồn tại! Vui lòng nhập mã khác.")
            continue
        break

    name = input("Nhập tên học sinh: ").strip().title()
    if name == "":
        print("[Lỗi]: Tên học sinh không được phép để trống!")
        return

    math_score = input_score_safe("Toán")
    english_score = input_score_safe("Anh")
    student_info_tuple = (math_score, english_score)

    new_student = {
        "id": student_id,
        "name": name,
        "info": student_info_tuple
    }
    book.append(new_student)
    print(f"Thành công: Đã thêm học sinh {student_id} vào hệ thống!")

def update_scores(book: list) -> None:
    print("\n--- CẬP NHẬT ĐIỂM SỐ ---")
    target_id = input("Nhập mã học sinh cần cập nhật: ").strip().upper()
    
    student = find_student_by_id(book, target_id)
    if student is None:
        print(f"[Thất bại]: Không tìm thấy mã học sinh {target_id} trong hệ thống!")
        return

    print(f"Đang tiến hành nhập điểm mới cho học sinh: {student['name']}")
    new_math = input_score_safe("Toán mới")
    new_english = input_score_safe("Anh mới")

    student["info"] = (new_math, new_english)
    print(f"Thành công: Đã cập nhật điểm cho học sinh {target_id}!")

def delete_student(book: list) -> None:
    print("\n--- XÓA HỒ SƠ HỌC SINH ---")
    target_id = input("Nhập mã học sinh cần xóa: ").strip().upper()
    
    student = find_student_by_id(book, target_id)
    if student is None:
        print(f"[Thất bại]: Không tìm thấy mã học sinh {target_id} để tiến hành xóa!")
        return

    book.remove(student)
    print(f"Thành công: Đã xóa hồ sơ học sinh {target_id} khỏi hệ thống!")

grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]

while True:
    print("\n=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===")
    print("1. Xem bảng điểm học sinh")
    print("2. Thêm hồ sơ học sinh mới")
    print("3. Cập nhật điểm số")
    print("4. Xóa hồ sơ học sinh")
    print("5. Thoát chương trình")
    print("================================")
    
    choice = input("Chọn chức năng (1-5): ").strip()
    
    match choice:
        case "1":
            display_grades(grade_book)
        case "2":
            add_student(grade_book)
        case "3":
            update_scores(grade_book)
        case "4":
            delete_student(grade_book)
        case "5":
            print("Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
            break
        case _:
            print("[Lỗi]: Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 5!")