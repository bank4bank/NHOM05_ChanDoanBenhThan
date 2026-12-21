# =====  KIỂM TRA VÀ CHUẨN BỊ DỮ LIỆU ĐẦU VÀO =====
# TV2 gửi dict -> TV3 kiểm tra -> TV4 nhận DataFrame để dự đoán.
# ===== BỔ SUNG KHI TÍCH HỢP: import thư viện kiểm tra số hữu hạn và tạo bảng =====
import math
import pandas as pd

# ===== danh sách cột; cách khai báo cột số được viết gọn =====
# Thứ tự 10 đặc trưng phải 
cot_chon = ['age', 'bp', 'sc', 'al', 'sg', 'bgr', 'bu', 'hemo', 'htn', 'dm']
cot_so_10 = cot_chon[:8]
cot_chu_10 = ['htn', 'dm']

# ===== tên biến tương thích và nhãn hiển thị =====
CAC_COT = cot_chon
NHAN_COT = {
    'age': 'Tuổi', 'bp': 'Huyết áp', 'sc': 'Creatinine máu',
    'al': 'Albumin nước tiểu', 'sg': 'Tỷ trọng nước tiểu',
    'bgr': 'Đường huyết', 'bu': 'Ure máu', 'hemo': 'Hemoglobin',
    'htn': 'Tăng huyết áp', 'dm': 'Đái tháo đường'
}


# ===== làm sạch chuỗi, chuẩn hóa về yes/no trước khi map =====
def _chuan_hoa_nhi_phan(gia_tri):
    # strip(): bỏ khoảng trắng; lower(): chuyển về chữ thường.
    # Không dùng int() để tránh biến giá trị sai như 0.5 thành 0.
    chuoi = str(gia_tri).strip().lower()
    if chuoi in ('1', '1.0', 'yes', 'có', 'co', 'true'):
        return "yes"
    if chuoi in ('0', '0.0', 'no', 'không', 'khong', 'false'):
        return "no"
    return None  # Không thuộc hai nhóm hợp lệ.


# ===== kiểm tra từng trường để hiển thị lỗi ngay dưới ô nhập =====
# Giữ nguyên các miền giá trị của đồ án, không phải ngưỡng chẩn đoán y khoa.
def kiem_tra_tung_cot(raw):
    loi = {}
    if not isinstance(raw, dict):
        return {"_chung": "Dữ liệu đầu vào phải là dict"}

    # Kiểm tra trường bắt buộc.
    for cot in CAC_COT:
        val = raw.get(cot)
        if val is None or str(val).strip() == "":
            loi[cot] = f"Vui lòng nhập đầy đủ: {NHAN_COT[cot]}"

    # Kiểm tra kiểu số và giá trị hữu hạn.
    du_lieu = {}
    for cot in cot_so_10:
        if cot in loi:
            continue
        try:
            val = float(raw[cot])
        except (ValueError, TypeError, OverflowError):
            loi[cot] = f"{NHAN_COT[cot]} phải là số hợp lệ"
            continue
        if not math.isfinite(val):
            loi[cot] = f"{NHAN_COT[cot]} phải là số hữu hạn"
            continue
        du_lieu[cot] = val

    # Kiểm tra đúng miền giá trị đã thống nhất.
    gioi_han = {
        "age": (1, 90), "bp": (30, 300), "sc": (0.1, 100),
        "bgr": (20, 1000), "bu": (1, 500), "hemo": (2, 25)
    }
    for cot in cot_so_10:
        if cot not in du_lieu:
            continue
        val = du_lieu[cot]
        if cot in gioi_han:
            min_val, max_val = gioi_han[cot]
            if not min_val <= val <= max_val:
                loi[cot] = f"{NHAN_COT[cot]} phải từ {min_val} đến {max_val}"
        elif cot == "al" and val not in (0, 1, 2, 3, 4, 5):
            loi[cot] = "Albumin nước tiểu phải từ 0 đến 5"
        elif cot == "sg" and val not in (1.005, 1.010, 1.015, 1.020, 1.025):
            loi[cot] = "Tỷ trọng nước tiểu không hợp lệ"

    # Kiểm tra hai lựa chọn Có/Không.
    for cot in cot_chu_10:
        if cot not in loi and _chuan_hoa_nhi_phan(raw[cot]) is None:
            loi[cot] = f"{NHAN_COT[cot]} phải là Có hoặc Không"

    return loi


# ===== Tạo DataFrame đúng 10 cột cho mô hình =====
def kiem_tra_du_lieu(raw):
    """Trả về (hợp lệ, thông báo lỗi đầu tiên, DataFrame hoặc None)."""
    loi = kiem_tra_tung_cot(raw)
    if loi:
        return False, next(iter(loi.values())), None

    # Chuyển kiểu số và chuẩn hóa hai cột chữ về yes/no.
    du_lieu = {cot: float(raw[cot]) for cot in cot_so_10}
    for cot in cot_chu_10:
        du_lieu[cot] = _chuan_hoa_nhi_phan(raw[cot])

    df = pd.DataFrame([du_lieu], columns=cot_chon)
    for cot in cot_chu_10:
        df[cot] = df[cot].map({'yes': 1, 'no': 0})
    # Pipeline TV4 thực hiện các bước điền thiếu/chuẩn hóa khi cần.
    return True, '', df
# ====================================

# ===== tên hàm tương thích =====
kiem_tra_va_chuan_bi_dau_vao = kiem_tra_du_lieu

# =====  kiểm thử độc lập =====
# Kiểm thử độc lập: chỉ chạy khi mở file này trực tiếp bằng Python.
if __name__ == '__main__':
    mau = dict(age='45', bp='80', sc='1.2', al='0', sg='1.020',
               bgr='110', bu='35', hemo='13', htn='Không', dm='Không')
    ok, msg, df = kiem_tra_du_lieu(mau)
    print('Hợp lệ:', ok)
    print(df if ok else msg)
# ====================================
