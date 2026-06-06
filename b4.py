""" (1) Phân tích Thiết kế Hàm (Bắt buộc) Trình bày tài liệu thiết kế trước khi bắt tay vào code. Với mỗi hàm nghiệp vụ (ít nhất 4 hàm nêu trên), hãy mô tả theo format:
Tên hàm:
Input (Tham số): (Ví dụ: records: List các dictionary).
Output (Trả về): (Trả về giá trị tính toán hay chỉ in ra màn hình None?)
Mô tả luồng xử lý (Pseudocode): Viết tóm tắt các bước hàm sẽ thực hiện. (Gợi ý: Sinh viên nên thiết kế thêm 1 hàm phụ trợ calculate_average(student) để dùng chung cho cả Chức năng 1, 3 và 4 nhằm giảm trùng lặp code).  
tên hàm: get_rank(average_score)
input (tham số):
    average_score (float)
output (trả về):
    trả về xếp loại học lực (str)
    - giỏi
    - khá
    - trung bình
    - yếu
mô tả luồng xử lý:
    nhận điểm trung bình
    so sánh với các mốc quy định
    trả về xếp loại tương ứng

tên hàm: validate_temp_list(student_records)
input (tham số):
    student_records (list)
output (trả về):
    True nếu danh sách có dữ liệu
    False nếu danh sách rỗng
mô tả luồng xử lý:
    kiểm tra độ dài danh sách
    nếu rỗng thì thông báo lỗi và trả về False
    ngược lại trả về True

tên hàm: find_student_by_id(student_records, student_id)
input (tham số):
    student_records (list)
    student_id (str)
output (trả về):
    trả về vị trí index của sinh viên nếu tìm thấy
    trả về -1 nếu không tìm thấy
mô tả luồng xử lý:
    duyệt danh sách sinh viên
    so sánh mã sinh viên với mã cần tìm
    nếu tìm thấy trả về index
    nếu duyệt hết vẫn không có thì trả về -1

tên hàm: calculate_average(student)
input (tham số):
    student (dict)
output (trả về):
    điểm trung bình của sinh viên (float)
mô tả luồng xử lý:
    lấy điểm toán, lý, hóa
    tính trung bình cộng
    trả về kết quả

tên hàm: display_grades(student_records)
input (tham số):
    student_records (list)
output (trả về):
    không trả về giá trị (None)
    hiển thị bảng điểm và học lực của sinh viên
mô tả luồng xử lý:
    kiểm tra danh sách có dữ liệu hay không
    duyệt từng sinh viên
    tính điểm trung bình
    lấy xếp loại
    in thông tin ra màn hình

tên hàm: update_student_score(student_records)
input (tham số):
    student_records (list)
output (trả về):
    không trả về giá trị (None)
    cập nhật điểm môn học cho sinh viên
mô tả luồng xử lý:
    kiểm tra danh sách
    nhập mã sinh viên
    tìm vị trí sinh viên theo mã
    nếu không tìm thấy thì thông báo lỗi
    nếu tìm thấy thì chọn môn học
    nhập điểm mới
    cập nhật dữ liệu
    thông báo cập nhật thành công

tên hàm: generate_report(student_records)
input (tham số):
    student_records (list)
output (trả về):
    không trả về giá trị (None)
    hiển thị báo cáo thống kê đỗ và trượt
mô tả luồng xử lý:
    kiểm tra danh sách
    duyệt toàn bộ sinh viên
    tính điểm trung bình
    đếm số sinh viên đỗ và trượt
    tính phần trăm
    in báo cáo thống kê

tên hàm: find_valedictorian(student_records)
input (tham số):
    student_records (list)
output (trả về):
    không trả về giá trị (None)
    hiển thị thông tin sinh viên thủ khoa
mô tả luồng xử lý:
    kiểm tra danh sách
    duyệt toàn bộ sinh viên
    tính điểm trung bình
    tìm sinh viên có điểm trung bình cao nhất
    in thông tin thủ khoa

tên hàm: main(student_records)
input (tham số):
    student_records (list)
output (trả về):
    điều hướng menu chương trình
mô tả luồng xử lý:
    hiển thị menu
    nhận lựa chọn người dùng
    gọi hàm tương ứng với chức năng được chọn
    lặp lại cho đến khi người dùng chọn thoát"""

# (2) Triển khai code
# Viết source code Python hoàn chỉnh dựa trên thiết kế.
# Sử dụng while True ở hàm main() để chạy menu.
# Xử lý trọn vẹn các Edge Cases đã nêu. Định dạng số thập phân hiển thị 2 chữ số sau dấu phẩy (ví dụ: 8.17).
student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002",
        "name": "Trần Thị B",
        "math": 4.0,
        "physics": 5.5,
        "chemistry": 5.0
    },
    {
        "student_id": "SV003",
        "name": "Lê Văn C",
        "math": 9.5,
        "physics": 9.0,
        "chemistry": 8.5
    }
]

def get_rank(average_score):
    """xếp loại"""
    if(average_score >= 8):
        return "Giỏi"
    elif(average_score >= 6.5):
        return "Khá"
    elif(average_score >= 5):
        return "Trung bình"
    else:
        return "Yếu"

def validate_temp_list(student_records):
    """Kiểm tra danh sách có rỗng không"""
    if(len(student_records) == 0):
        print("Hệ thống chưa có dữ liệu sinh viên")
        return False
    return True

def find_student_by_id(student_records, student_id):
    """Tìm sinh viên bằng id"""
    for i in range(len(student_records)):
        if (student_id == student_records[i].get("student_id")):
            return i
    return -1

def validate_score(score_input):
    """Kiểm tra điểm có hợp lệ hay không"""
    score_input = score_input.strip()

    if (score_input.replace(".", "", 1).isdigit()):
        score = float(score_input)

        if (0 <= score <= 10):
            return True

    return False

def display_grades(student_records):
    """Hiện thị bảng điểm và học lực"""
    count = 1 

    if (not validate_temp_list(student_records)):
        return

    print("--- BẢNG ĐIỂM SINH VIÊN ---")
    for item in student_records:
        average_score = (item.get("math") + item.get("physics") + item.get("chemistry")) / 3
        rank = get_rank(average_score)
        print(f"{count}. [{item.get("student_id")}] {item.get("name"):<15} | Toán: {item.get("math"):<5} | Lý: {item.get("physics"):<5} | Hóa: {item.get("chemistry"):<5} | ĐTB: {average_score:.2f} - {rank}")
    print("---------------------------")

def update_student_score(student_records):
    """Cập nhật điểm sinh viên"""
    if(not validate_temp_list(student_records)):
        return

    student_id = input("Nhập mã sinh viên cần cập nhật: ").strip().upper()

    index = find_student_by_id(student_records, student_id)
    if (index != -1):
        choose_subject = input("Chọn môn học (1-Toán, 2-Lý, 3-Hóa): ")
        if (choose_subject == "1"):
            while True:
                new_score = input("Nhập điểm mới: ")
                if (validate_score(new_score)):
                    new_score = float(new_score)
                    student_records[index]["math"] = new_score
                    print(f">> Đã cập nhật điểm Toán của sinh viên {student_records[index].get('name')} thành {new_score}.")
                    break
                print("Điểm không hợp lệ, phải là số từ 0 đến 10")
        elif (choose_subject == "2"):
            while True:
                new_score = input("Nhập điểm mới: ")
                if (validate_score(new_score)):
                    new_score = float(new_score)
                    student_records[index]["physics"] = new_score
                    print(f">> Đã cập nhật điểm Vật lý của sinh viên {student_records[index].get('name')} thành {new_score}.")
                    break
                print("Điểm không hợp lệ, phải là số từ 0 đến 10")
        elif (choose_subject == "3"):
            while True:
                new_score = input("Nhập điểm mới: ")
                if (validate_score(new_score)):
                    new_score = float(new_score)
                    student_records[index]["chemistry"] = new_score
                    print(f">> Đã cập nhật điểm Hóa của sinh viên {student_records[index].get('name')} thành {new_score}.")
                    break
                print("Điểm không hợp lệ, phải là số từ 0 đến 10")
        else:
            print("Lựa chọn không hợp lệ")
    else:
        print(f"Không tìm thấy sinh viên mang mã {student_id} trong hệ thống!")

def generate_report(student_records):
    """Báo cáo đỗ / trượt"""
    total_pass = 0
    total_fail = 0
    if(not validate_temp_list(student_records)):
        return

    print("--- BÁO CÁO HỌC VỤ ---")
    for i in range(len(student_records)):
        average_score = (student_records[i].get("math") + student_records[i].get("physics") + student_records[i].get("chemistry")) / 3
        if(average_score >= 5):
            total_pass += 1
            percent_pass = (total_pass / len(student_records)) * 100
        else:
            total_fail += 1
            percent_fail = (total_fail / len(student_records)) * 100
    print(f"Tổng số sinh viên: {len(student_records)}")
    print(f"Số lượng qua môn (ĐTB >= 5.0): {total_pass} sinh viên (Chiếm {percent_pass:.2f} %)")
    print(f"Số lượng trượt (ĐTB < 5.0): {total_fail} sinh viên (Chiếm {percent_fail:.2f} %)")
    print("----------------------")

def find_valedictorian(student_records):
    """Tìm sinh viên thủ khoa"""
    if(not validate_temp_list(student_records)):
        return

    highest_avg = 0
    student_top = None

    for item in student_records:
        average_score = (item.get("math") + item.get("physics") + item.get("chemistry")) / 3
        if (average_score > highest_avg):
            highest_avg = average_score
            student_top = item

    print("--- VINH DANH THỦ KHOA ---")
    print(f"Sinh viên: {student_top.get("name")} (Mã: {student_top.get("student_id")})")
    print(f"Điểm Trung Bình: {highest_avg:.2f}")
    print("Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa!")
    print("--------------------------")

def main(student_records):
    while True:
        print("===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====")
        print("1. Xem bảng điểm và học lực")
        print("2. Cập nhật điểm thi sinh viên")
        print("3. Báo cáo thống kê (Đỗ/Trượt)")
        print("4. Tìm sinh viên Thủ khoa")
        print("5. Thoát chương trình")
        print("-" * 40)

        choose = input("Chọn chức năng (1-5): ")

        match choose:
            case "1":
                display_grades(student_records)
            case "2":
                update_student_score(student_records)
            case "3":
                generate_report(student_records)
            case "4":
                find_valedictorian(student_records)
            case "5":
                print("Cảm ơn bạn đã sử dụng hệ thống!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

main(student_records)