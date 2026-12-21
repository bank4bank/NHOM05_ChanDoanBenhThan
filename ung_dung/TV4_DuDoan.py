import os
import joblib
import pandas as pd

# Danh sách 10 đặc trưng 
DAC_TRUNG = ['age', 'bp', 'sc', 'al', 'sg', 'bgr', 'bu', 'hemo', 'htn', 'dm']

_THU_MUC_HIEN_TAI = os.path.dirname(os.path.abspath(__file__))

_DUONG_DAN_MO_HINH = os.path.join(os.path.dirname(_THU_MUC_HIEN_TAI), 'mo_hinh', 'mo_hinh.joblib')

_mo_hinh = joblib.load(_DUONG_DAN_MO_HINH)


# ===== chuẩn hóa đầu vào =====
def _chuan_hoa_nhi_phan(gia_tri) -> float:
    """Chuyển đổi linh hoạt Có/Không, yes/no, True/False hoặc 1/0 về 1.0 / 0.0."""
    if isinstance(gia_tri, (int, float, bool)):
        return float(int(gia_tri))
    chuoi = str(gia_tri).strip().lower()
    if chuoi in {'1', '1.0', 'yes', 'có', 'co', 'true'}:
        return 1.0
    if chuoi in {'0', '0.0', 'no', 'không', 'khong', 'false'}:
        return 0.0
    raise ValueError(f"Giá trị nhị phân không hợp lệ: {gia_tri}")


def _chuan_hoa_dong(du_lieu_dict: dict) -> dict:
    dong = {}
    for col in DAC_TRUNG:
        if col not in du_lieu_dict:
            raise KeyError(f"Thiếu đặc trưng đầu vào: '{col}'")
        if col in {'htn', 'dm'}:
            dong[col] = _chuan_hoa_nhi_phan(du_lieu_dict[col])
        else:
            dong[col] = float(du_lieu_dict[col])
    return dong


# =====  dự đoán bằng mô hình đã lưu =====
def du_doan(du_lieu_hop_le) -> str:
    """
    Nhận dữ liệu đầu vào đã kiểm tra hợp lệ từ TV3 (TV3_XuLyDuLieu.py) gồm 10 đặc trưng:
    ['age', 'bp', 'sc', 'al', 'sg', 'bgr', 'bu', 'hemo', 'htn', 'dm'].
    Trả về nhãn dự đoán thật: 'ckd' hoặc 'notckd'.
    """
    if isinstance(du_lieu_hop_le, pd.DataFrame):
        df_temp = du_lieu_hop_le[DAC_TRUNG].copy()
        for col in ['htn', 'dm']:
            df_temp[col] = df_temp[col].apply(_chuan_hoa_nhi_phan)
        df_input = df_temp
    elif isinstance(du_lieu_hop_le, dict):
        df_input = pd.DataFrame([_chuan_hoa_dong(du_lieu_hop_le)])
    elif isinstance(du_lieu_hop_le, (list, tuple)):
        if len(du_lieu_hop_le) != len(DAC_TRUNG):
            raise ValueError(f"Cần đúng {len(DAC_TRUNG)} đặc trưng: {DAC_TRUNG}")
        du_lieu_dict = dict(zip(DAC_TRUNG, du_lieu_hop_le))
        df_input = pd.DataFrame([_chuan_hoa_dong(du_lieu_dict)])
    else:
        raise TypeError("Đầu vào phải là dict, list/tuple hoặc pandas.DataFrame.")

    ket_qua_so = _mo_hinh.predict(df_input)[0]
    return "ckd" if int(ket_qua_so) == 1 else "notckd"


# ===== kiểm thử độc lập =====
if __name__ == "__main__":
    # Kiểm tra với đúng bộ giá trị mặc định trên giao diện minh họa của nhóm
    mau_giao_dien = {
        'age': 45,
        'bp': 80,
        'sc': 1.2,
        'al': 0,
        'sg': 1.020,
        'bgr': 110,
        'bu': 35,
        'hemo': 13,
        'htn': 'Không',
        'dm': 'Không'
    }
    print("Kết quả kiểm thử du_doan.py (10 cột):", du_doan(mau_giao_dien))
