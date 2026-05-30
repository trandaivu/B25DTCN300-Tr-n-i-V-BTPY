import json
import os

FILE_NAME = "data.json"


# ================== XỬ LÝ FILE ==================
def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    return []


def save_data(ds_sv):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(ds_sv, file, indent=4, ensure_ascii=False)


# ================== HÀM NGHIỆP VỤ ==================
def tinh_diem_tb(toan, ly, hoa):
    return round((toan + ly + hoa) / 3, 2)


def xep_loai(diem_tb):
    if diem_tb < 5:
        return "Yếu"
    elif diem_tb < 7:
        return "Trung Bình"
    elif diem_tb < 8:
        return "Khá"
    else:
        return "Giỏi"


def hien_thi(ds_sv):
    if not ds_sv:
        print("Danh sách sinh viên trống!")
        return

    print("\n{:<10} {:<25} {:<8} {:<8} {:<8} {:<10} {:<15}".format(
        "Mã SV", "Tên", "Toán", "Lý", "Hóa", "Điểm TB", "Xếp Loại"))

    for sv in ds_sv:
        print("{:<10} {:<25} {:<8} {:<8} {:<8} {:<10} {:<15}".format(
            sv["id"],
            sv["ten"],
            sv["diem_toan"],
            sv["diem_ly"],
            sv["diem_hoa"],
            sv["diem_tb"],
            sv["xep_loai"]
        ))


def them_sinh_vien(ds_sv):
    ma_sv = input("Nhập mã sinh viên: ")

    for sv in ds_sv:
        if sv["id"] == ma_sv:
            print("Mã sinh viên đã tồn tại!")
            return

    ten = input("Nhập tên sinh viên: ")

    toan = float(input("Điểm Toán: "))
    ly = float(input("Điểm Lý: "))
    hoa = float(input("Điểm Hóa: "))

    if not (0 <= toan <= 10 and 0 <= ly <= 10 and 0 <= hoa <= 10):
        print("Điểm phải từ 0 đến 10!")
        return

    diem_tb = tinh_diem_tb(toan, ly, hoa)

    sv = {
        "id": ma_sv,
        "ten": ten,
        "diem_toan": toan,
        "diem_ly": ly,
        "diem_hoa": hoa,
        "diem_tb": diem_tb,
        "xep_loai": xep_loai(diem_tb)
    }

    ds_sv.append(sv)
    save_data(ds_sv)
    print("Thêm sinh viên thành công!")


def cap_nhat(ds_sv):
    ma_sv = input("Nhập mã SV cần cập nhật: ")

    for sv in ds_sv:
        if sv["id"] == ma_sv:
            sv["diem_toan"] = float(input("Điểm Toán mới: "))
            sv["diem_ly"] = float(input("Điểm Lý mới: "))
            sv["diem_hoa"] = float(input("Điểm Hóa mới: "))

            sv["diem_tb"] = tinh_diem_tb(
                sv["diem_toan"],
                sv["diem_ly"],
                sv["diem_hoa"]
            )

            sv["xep_loai"] = xep_loai(sv["diem_tb"])

            save_data(ds_sv)
            print("Cập nhật thành công!")
            return

    print("Không tìm thấy sinh viên!")


def xoa_sinh_vien(ds_sv):
    ma_sv = input("Nhập mã SV cần xóa: ")

    for sv in ds_sv:
        if sv["id"] == ma_sv:
            xac_nhan = input("Bạn có chắc muốn xóa? (y/n): ")

            if xac_nhan.lower() == "y":
                ds_sv.remove(sv)
                save_data(ds_sv)
                print("Đã xóa sinh viên!")
            return

    print("Không tìm thấy sinh viên!")


def tim_kiem(ds_sv):
    tu_khoa = input("Nhập tên hoặc mã SV: ").lower()

    ket_qua = []

    for sv in ds_sv:
        if (tu_khoa in sv["id"].lower() or
                tu_khoa in sv["ten"].lower()):
            ket_qua.append(sv)

    hien_thi(ket_qua)


def sap_xep(ds_sv):
    print("1. Điểm TB giảm dần")
    print("2. Tên A-Z")

    chon = input("Chọn: ")

    if chon == "1":
        ds_sv.sort(key=lambda x: x["diem_tb"], reverse=True)
    elif chon == "2":
        ds_sv.sort(key=lambda x: x["ten"])

    hien_thi(ds_sv)


def thong_ke(ds_sv):
    gioi = kha = tb = yeu = 0

    for sv in ds_sv:
        match sv["xep_loai"]:
            case "Giỏi":
                gioi += 1
            case "Khá":
                kha += 1
            case "Trung Bình":
                tb += 1
            case "Yếu":
                yeu += 1

    print(f"Giỏi: {gioi}")
    print(f"Khá: {kha}")
    print(f"Trung Bình: {tb}")
    print(f"Yếu: {yeu}")


def max_min_diem(ds_sv):
    if not ds_sv:
        print("Danh sách trống!")
        return

    max_tb = max(ds_sv, key=lambda x: x["diem_tb"])
    min_tb = min(ds_sv, key=lambda x: x["diem_tb"])

    print("\nSinh viên điểm cao nhất:")
    hien_thi([max_tb])

    print("\nSinh viên điểm thấp nhất:")
    hien_thi([min_tb])


def phan_loai(ds_sv):
    for sv in ds_sv:
        sv["xep_loai"] = xep_loai(sv["diem_tb"])

    hien_thi(ds_sv)


# ================== MENU ==================
def menu():
    print("\n========== QUẢN LÝ SINH VIÊN ==========")
    print("1. Hiển thị danh sách sinh viên")
    print("2. Thêm mới sinh viên")
    print("3. Cập nhật sinh viên")
    print("4. Xóa sinh viên")
    print("5. Tìm kiếm sinh viên")
    print("6. Sắp xếp danh sách sinh viên")
    print("7. Thống kê điểm TB")
    print("8. Sinh viên điểm TB cao nhất/thấp nhất")
    print("9. Phân loại học lực")
    print("0. Thoát")


# ================== CHƯƠNG TRÌNH CHÍNH ==================
ds_sv = load_data()

while True:
    menu()
    lua_chon = input("Nhập lựa chọn: ")

    match lua_chon:
        case "1":
            hien_thi(ds_sv)

        case "2":
            them_sinh_vien(ds_sv)

        case "3":
            cap_nhat(ds_sv)

        case "4":
            xoa_sinh_vien(ds_sv)

        case "5":
            tim_kiem(ds_sv)

        case "6":
            sap_xep(ds_sv)

        case "7":
            thong_ke(ds_sv)

        case "8":
            max_min_diem(ds_sv)

        case "9":
            phan_loai(ds_sv)

        case "0":
            print("Thoát chương trình!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")