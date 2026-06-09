# Dữ liệu ban đầu (Mock data toàn cục)
er_patients = [
    "ER01|Nguyen Van Quan|HR:115|TEMP:39.5",
    "ER02|Tran Thi Binh|HR:80|TEMP:37.0",
    "ER03|Le Van Cuong|HR:130|TEMP:40"
]

# ==========================================
# CÁC HÀM PHỤ TRỢ (HELPER FUNCTIONS)
# ==========================================

def find_patient_index(patients: list, er_id: str) -> int:
    """
    Tìm vị trí index của bệnh nhân dựa trên mã ER.
    Trả về index nếu tìm thấy, ngược lại trả về -1.
    """
    clean_id = er_id.strip().upper()
    for index, patient in enumerate(patients):
        if patient.startswith(clean_id + "|"):
            return index
    return -1
    


def extract_vital_value(vital_string: str) -> float:
    """
    Nhận vào chuỗi sinh hiệu (Ví dụ: "HR:115" hoặc "TEMP:39.5"),
    băm chuỗi bằng split(':') và trả về giá trị số kiểu float.
    """
    try:
        parts = vital_string.split(":")
        
        return float(parts[1])
    except (IndexError, ValueError):
        return 0.0
    

# ==========================================
# CÁC HÀM NGHIỆP VỤ CHÍNH (MAIN FUNCTIONS)
# ==========================================

def display_dashboard(patients: list):
    
    if not patients:
        print("Đang trống")
        return
    
    """Chức năng 1: Bảng theo dõi bệnh nhân hiện tại."""
    for position, patient in enumerate(patients, start=1):
    
        # tách chuỗi ra thành từng phần
        info = patient.split("|")
        
        er_id = info[0]
        p_name = info[1]
        
        hr_value = info[2].split(":")[1]
        temp_value = info[3].split(":")[1]
        
        print(f"{position}. [{er_id}] {p_name:<15} | Nhịp tim: {hr_value} bpm | Nhiệt độ: {temp_value} °C")
                
        print("-----------------------------------------------------------------")


def admit_patient(patients: list):
    """Chức năng 2: Tiếp nhận ca cấp cứu mới và validate sinh hiệu."""
    
    print("\n--- TIẾP NHẬN CA CẤP CỨU MỚI ---")
    
    # 1. Nhập và kiểm tra Mã ER (Bẫy trống & Bẫy trùng mã)
    while True:
        er_id = input("Nhập mã ER: ").strip().upper()
        if not er_id:
            print("Mã ER không được để trống!")
            continue
        
        # Gọi hàm phụ trợ kiểm tra trùng mã
        if find_patient_index(patients, er_id) != -1:
            print("\nMã ca cấp cứu đã tồn tại!\n")
            return  # Thoát hàm quay về Menu chính theo đúng mẫu nghiệp vụ đề bài
        break

    # 2. Nhập và chuẩn hóa Tên bệnh nhân (Bẫy chuỗi rỗng)
    while True:
        p_name = input("Nhập tên bệnh nhân: ").strip().title()
        if not p_name:
            print("\nTên bệnh nhân không được để trống!\n")
            return  # Thoát hàm quay về Menu chính theo biểu mẫu
        break
    
    
    # 3. Nhập và kiểm tra Nhịp tim HR (Bẫy nhập chữ, bẫy số <= 0)
    while True:
        hr_raw = input("Nhập nhịp tiêm HR: ").strip()
        
        if not hr_raw.isdigit():
            print("\nSinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")
            continue
        
        hr_value = int(hr_raw)
        if not hr_value:
            print("\nSinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")
            continue
        
        break
    
    hr_string = f"HR:{hr_value}"   
    # 4. Nhập và kiểm tra nhiệt độ
    while True:
        temp_raw = input("Nhập nhiệt độ TEMP: ").strip()
        
        if not temp_raw.replace(".", "", 1).isdigit():
            print("\nnhiệt độ không hợp lệ, vui lòng nhập số lớn hơn 0!")
            continue
        
        temp_value = float(temp_raw)
        if not hr_value:
            print("\nnhiệt độ không hợp lệ, vui lòng nhập số lớn hơn 0!")
            continue
        
        break
    
    temp_string = f"TEMP:{temp_value}"   
    er_list = [er_id, p_name, hr_string, temp_string]
    
    er_string = "|".join(er_list)
    er_patients.append(er_string)
    print("Tiếp nhận ca mới thành công!")

def update_vitals(patients: list):
    """Chức năng 3: Cập nhật lại sinh hiệu (HR hoặc TEMP) theo mã ER."""
    print("--- CẬP NHẬT LẠI SINH HIỆU ---")
    while True:
        er_id = input("Mời bạn nhập vào mã cần cập nhật: ").strip().upper()
        
        if not er_id:
            print("Không được để trông!")
            continue
        break
    
    found_patient = find_patient_index(patients, er_id)
    
    if found_patient == -1:
        print(f"Không tìm thấy mã bệnh nhân: {er_id}")
        return
    
    # tách thông tin bệnh nhân ra
    info = patients[found_patient].split("|")
    p_name = info[1]
    old_hr_value = info[2]
    old_temp_value = info[3]
    
    
    # tìm thấy
    print(f"Tìm thấy bệnh nhân: {p_name}")
    print(f"Sinh hiệu hiện tại: {old_hr_value} | {old_temp_value}")
    
    choose_update_value = int(input("""
Bạn muốn cập nhật:
1. Nhịp tim HR
2. Nhiệt độ TEMP
chọn: """))
    
    match choose_update_value:
        case 1:
            try:
                new_hr_raw = input("Nhập nhiệt nhịp  ttim: ")
                
                if not new_hr_raw.isdigit():
                    print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")
                    
                new_hr_value = int(new_hr_raw)
                if new_hr_value <= 0:
                    print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")
                
                info[2] = f"HR:{new_hr_value}"
                
                
            except ValueError:
                print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")
            
        case 2:
            new_temp_raw = input("Nhập nhiệt độ mới: ").strip()
            # Bẫy check số thực float
            if not new_temp_raw.replace(".", "", 1).isdigit() or float(new_temp_raw) < 36.5:
                print("\nSinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")
                
            # Ghi đè chuỗi sinh hiệu mới vào index 3
            info[3] = f"TEMP:{float(new_temp_raw):.1f}"
            print("\nCập nhật nhiệt độ thành công!")
            
        case _:
            print("Không hợp lệ chọn lại!")

    update_record = "|".join(info)
    patients[found_patient] = update_record

def trigger_red_alert(patients: list):
    """Chức năng 4: BÁO ĐỘNG ĐỎ - Sàng lọc ca nguy kịch (HR > 100 hoặc TEMP >= 39.0)."""
    
    if not patients:
        print("Khoa cấp cứu hiện đang trống.")
        return
    
    emergency_case = 0
    print("!!! BÁO ĐỘNG ĐỎ - DANH SÁCH BỆNH NHÂN NGUY KỊCH !!!")
    for position, patient in enumerate(patients, start=1):
        info = patient.split("|")
        er_id = info[0]
        p_name = info[1]
        
        hr_string = info[2].split(":")[1]
        temp_string = info[3].split(":")[1]
        
        hr_value, temp_value = int(hr_string), float(temp_string)

        if hr_value > 100 or temp_value >= 39.0:
            emergency_case += 1
            print(f"{emergency_case}. [{er_id}] {p_name} | HR: {hr_value} bpm | TEMP: {temp_value} Độ C | CẦN XỬ LÝ KHẨN CẤN")
    print("-----------------------------------------------------")
    if emergency_case == 0:
            print("Không có bệnh nhân nguy kịch tại thời điểm hiện tại.")
    else:
        print(f"Tổng số ca nguy kịch: {emergency_case}")
        
    


# ==========================================
# CHỨC NĂNG 5: XUẤT VIỆN / CHUYỂN KHOA
# ==========================================
def discharge_patient(patients: list):
    """
    Tìm vị trí bệnh nhân theo mã ER, lấy thông tin tên,
    và tiến hành xóa hồ sơ (pop) khỏi danh sách theo dõi.
    """
    print("\n--- XUẤT VIỆN / CHUYỂN KHOA ---")
    er_id = input("Nhập mã ER cần xóa khỏi hệ thống: ").strip().upper()
    
    # Bẫy lỗi 1: Người dùng nhập chuỗi rỗng hoặc toàn khoảng trắng
    if not er_id:
        print("Mã ER không được để trống!")
        return

    # Bước 1: Gọi hàm phụ trợ tìm index của bệnh nhân trong list
    idx = find_patient_index(patients, er_id)
    
    # Bẫy lỗi 2: Mã ER không tồn tại trên hệ thống màn hình theo dõi
    if idx == -1:
        print("Không tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")
        return

    # Bước 2: Tách chuỗi để lấy tên bệnh nhân trước khi xóa
    # Chuỗi mẫu: "ER02|Tran Thi Binh|HR:80|TEMP:37.0" -> Tên nằm ở index 1 sau khi split
    patient_info = patients[idx].split("|")
    p_name = patient_info[1]

    # Bước 3: Sử dụng phương thức .pop() với chỉ mục idx để xóa dứt điểm hồ sơ
    patients.pop(idx)

    # In thông báo thành công ra màn hình theo đúng định dạng mẫu
    print(f"Đã chuyển khoa thành công cho bệnh nhân {p_name}!")
    

# ==========================================
# HÀM ĐIỀU HƯỚNG CHÍNH (MAIN MENU)
# ==========================================
def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ CẤP CỨU RIKKEI ER =====")
        print("1. Bảng theo dõi bệnh nhân")
        print("2. Tiếp nhận ca cấp cứu mới")
        print("3. Cập nhật lại sinh hiệu")
        print("4. BÁO ĐỘNG ĐỎ Lọc bệnh nhân nguy kịch")
        print("5. Xuất viện / Chuyển khoa")
        print("6. Thoát chương trình")
        print("=============================================")
        
        try:
            choice = int(input("Chọn chức năng (1-6): "))

            if choice < 1 or choice > 6:
                print("-> LỖI: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6!")
                continue

            match choice:
                case 1:
                    display_dashboard(er_patients)
                case 2:
                    admit_patient(er_patients)
                case 3:
                    update_vitals(er_patients)
                case 4:
                    trigger_red_alert(er_patients)
                case 5:
                    discharge_patient(er_patients)
                case 6:
                    print("\n>> Kết thúc ca trực an toàn. Cảm ơn bác sĩ!")
                    break
        except ValueError:
            print("-> LỖI: Định dạng không hợp lệ, vui lòng nhập số nguyên từ 1 đến 6!")

if __name__ == "__main__":
    main()