student_list= []

def show_student(student_list):
    if len(student_list) == 0:
        print("Chưa có học sinh nào")
    else: 
        for value in student_list:
            print(f"Mã SV: {value['student_id']} | Họ tên SV: {value['student_name']} | Điểm Toán: {value['math']} | Điểm Lý: {value['physic']} | Điểm Hoá: {value['chemistry']} | Điểm TB: {value['avg']} | Xếp loại: {value['performance']}")

def input_score(subject):
    while True:
        score = input(f"Nhập vào điểm cho môn {subject}: ").strip()
        if not score.isdigit():
            print("Điểm không hợp lệ")
            continue
        elif float(score) > 10 or float(score) < 0:
            print("Điểm không hợp lệ")
            continue
        else: 
            score = float(score)
            return score

def get_performance(avg):
    if avg < 5:
        return "Yếu"
    elif 5<= avg and avg < 7:
        return "Trung bình"
    elif 7<= avg and avg < 8:
        return "Khá"
    else:
        return "Giỏi"
    
def add_student(student_list):
    while True:
        student_id = input("Nhập vào id: ").strip().upper()
        found = False
        for i in student_list:
            if i["student_id"] == student_id:
                found = True
        if found == True:
            print("Mã sinh viên đã tồn tại")
            continue
        elif student_id == "":
            print("Mã sinh viên ko để trống")
        else:
            break
    while True:
        student_name = input("Nhập tên sinh viên:").strip().title()
        if student_name == "":
            print("Tên sinh viên không được để trống")
            continue
        else: 
            break
    math = input_score("Toán")
    physic = input_score("Lý")
    chemistry = input_score("Hoá")
    avg = (math + physic + chemistry) / 3
    performance = get_performance(avg)
    new_student = {
        "student_id": student_id,
        "student_name": student_name,
        "math": math,
        "physic": physic,
        "chemistry": chemistry,
        "avg": avg,
        "performance": performance
    }
    student_list.append(new_student)
    print("Thêm thành công")

def update_student(student_list):
    while True:
        student_id = input("Nhập vào id cần sửa: ").strip().upper()
        found = False
        for i in student_list:
            if i['student_id'] == student_id:
                found = True
        if student_id == "":
            print("Mã sinh viên không để trống")
            continue
        elif found == False:
            print(f"Không tìm thấy mã sinh viên {student_id}")
            break
        else:
            print("-----Nhập điểm mới-----")
            for i in student_list:
                i["math"] = input_score("Toán")
                i["physic"] = input_score("Lý")
                i["chemistry"] = input_score("Hoá")
                i["avg"] = (i["math"] + i["physic"] + i["chemistry"]) / 3
                i["performance"] = get_performance(i["avg"])
            print("Sửa thành công")
            break
def delete_student(student_list):
    while True:
        student_id = input("Nhập vào id cần xoá: ").strip().upper()
        found = False
        for i in student_list:
            if i['student_id'] == student_id:
                found = True
        if student_id == "":
            print("Mã sinh viên không để trống")
            continue
        elif found == False:
            print(f"Không tìm thấy mã sinh viên {student_id}")
            break
        else:
            sub_choice = int(input("Bạn có muốn xoá (1- có | 0 - không): "))
            if sub_choice == 1:
                for i in student_list:
                    if i['student_id'] == student_id:
                        student_list.remove(i)
                        break
                break
            elif sub_choice == 0:
                print("Đã huỷ xoá")
                break
            else: 
                print("Lựa chọn không hợp lệ")
                break
def find_student(student_list):
    while True:
        student_id = input("Nhập vào id cần tìm: ").strip().upper()
        if student_id == "":
            print("Mã sinh viên không để trống")
            continue
        found = False
        for i in student_list:
            if i['student_id'] == student_id:
                found = True
                print(f"Mã SV: {i['student_id']} | Họ tên SV: {i['student_name']} | Điểm Toán: {i['math']} | Điểm Lý: {i['physic']} | Điểm Hoá: {i['chemistry']} | Điểm TB: {i['avg']} | Xếp loại: {i['performance']}")
        if found == False:
            print(f"Không tìm thấy sv mã {student_id}")
            break
        else:
            break
while True:
    print(
    """
    1.Hiển thị danh sách sinh viên
    2.Tiếp nhận sinh viên
    3.Cập nhật kết quả học tập
    4.xoá sinh viên
    5.tìm kiếm sinh viên
    6.THống kê điểm trung bình
    7.Phân loại học lực
    8.Thoát
    """
    )
    choice = input("Lựa chọn của bạn: ")
    if not choice.isdigit():
        print("Không hợp lệ")
        continue
    choice = int(choice)
    match choice:
        case 1:
            show_student(student_list)
        case 2:
            add_student(student_list)
        case 3:
            update_student(student_list)
        case 4:
            delete_student(student_list)
        case 5:
            find_student(student_list)