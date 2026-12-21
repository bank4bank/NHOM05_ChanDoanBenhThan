# ===== CODE GỐC TV5: ve_mo_hinh.py =====
# Giữ nguyên nghiệp vụ và giao diện; phần sửa đường dẫn (nếu có) được đánh dấu riêng.
import json
from pathlib import Path
import sys
from typing import Any, Dict
import pandas as pd
import streamlit as st


# ===== CHỈNH SỬA KHI TÍCH HỢP: thư mục gốc Final =====
BASE_DIR = Path(__file__).resolve().parent.parent
# ====================================
EVAL_DIR = BASE_DIR / "danh_gia"
INFO_JSON_PATH = EVAL_DIR / "thong_tin_mo_hinh.json" if (EVAL_DIR / "thong_tin_mo_hinh.json").exists() else BASE_DIR / "thong_tin_mo_hinh.json"
METRICS_CSV_PATH = EVAL_DIR / "bang_chi_so_test.csv" if (EVAL_DIR / "bang_chi_so_test.csv").exists() else BASE_DIR / "bang_chi_so_test.csv"
CM_IMAGE_PATH = EVAL_DIR / "confusion_matrix.png" if (EVAL_DIR / "confusion_matrix.png").exists() else BASE_DIR / "confusion_matrix.png"


MAC_DINH: Dict[str, Any] = {
    "nguon_du_lieu": "Kaggle – Bộ dữ liệu bệnh thận gồm 400 mẫu, 26 cột",
    "thuat_toan": "SVM (RBF Kernel, C=50, gamma='scale')",
    "nguon_mo_hinh": "mo_hinh/mo_hinh.joblib",
    "so_luong_dac_trung": 10,
    "danh_sach_dac_trung": ["age", "bp", "sc", "al", "sg", "bgr", "bu", "hemo", "htn", "dm"],
    "kich_thuoc_tap_train": 320,
    "kich_thuoc_tap_test": 80,
    "chi_so_test": {
        "accuracy": 0.9875,
        "accuracy_pct": "98.75%",
        "precision": 1.0000,
        "precision_pct": "100.00%",
        "recall": 0.9800,
        "recall_pct": "98.00%",
        "f1_score": 0.9899,
        "f1_score_pct": "98.99%",
    },
    "confusion_matrix": {"tn": 30, "fp": 0, "fn": 1, "tp": 49},
}


def doc_thong_tin() -> Dict[str, Any]:
    if INFO_JSON_PATH.exists():
        try:
            with open(INFO_JSON_PATH, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, dict):
                    return data
        except Exception:
            pass
    return MAC_DINH


def hien_mo_hinh() -> None:
    info = doc_thong_tin()
    metrics = info.get("chi_so_test", MAC_DINH["chi_so_test"])
    cm_info = info.get("confusion_matrix", MAC_DINH["confusion_matrix"])

    st.markdown("# Về mô hình")
    st.markdown(
        "Tìm hiểu mô hình dự đoán bệnh thận và kết quả đánh giá trên tập kiểm tra độc lập gồm 80 mẫu."
    )

    col_info, col_chart = st.columns([1.05, 1.15], gap="large")

    with col_info:
        card_html = f"""
        <div style="border:1px solid #e5dcf7;border-radius:17px;padding:20px;background:#ffffff;
                    box-shadow:0 5px 20px #3923650b;">
            <h3 style="margin:0 0 12px;color:#28125e;font-size:19px;">Thông tin chung</h3>
            <div style="display:flex;justify-content:space-between;border-bottom:1px solid #e5dcf7;padding:10px 0;font-size:14px;">
                <span style="color:#59477d;">Nguồn dữ liệu</span>
                <b style="color:#28125e;text-align:right;">Kaggle – Bộ dữ liệu bệnh thận 400 mẫu</b>
            </div>
            <div style="display:flex;justify-content:space-between;border-bottom:1px solid #e5dcf7;padding:10px 0;font-size:14px;">
                <span style="color:#59477d;">Thuật toán sử dụng</span>
                <b style="color:#28125e;text-align:right;">{info.get('thuat_toan', "SVM (RBF Kernel, C=50, gamma='scale')")}</b>
            </div>
            <div style="display:flex;justify-content:space-between;border-bottom:1px solid #e5dcf7;padding:10px 0;font-size:14px;">
                <span style="color:#59477d;">Số lượng đặc trưng</span>
                <b style="color:#28125e;text-align:right;">{info.get('so_luong_dac_trung', 10)} đặc trưng đầu vào</b>
            </div>
            <div style="display:flex;justify-content:space-between;border-bottom:1px solid #e5dcf7;padding:10px 0;font-size:14px;">
                <span style="color:#59477d;">Chia tập dữ liệu</span>
                <b style="color:#28125e;text-align:right;">{info.get('kich_thuoc_tap_train', 320)} mẫu huấn luyện / {info.get('kich_thuoc_tap_test', 80)} mẫu kiểm tra</b>
            </div>
            <div style="display:flex;justify-content:space-between;border-bottom:1px solid #e5dcf7;padding:10px 0;font-size:14px;">
                <span style="color:#59477d;">Accuracy</span>
                <b style="color:#6237bc;font-size:15px;">{metrics.get('accuracy_pct', '98.75%')}</b>
            </div>
            <div style="display:flex;justify-content:space-between;border-bottom:1px solid #e5dcf7;padding:10px 0;font-size:14px;">
                <span style="color:#59477d;">Precision</span>
                <b style="color:#146747;font-size:15px;">{metrics.get('precision_pct', '100.00%')}</b>
            </div>
            <div style="display:flex;justify-content:space-between;border-bottom:1px solid #e5dcf7;padding:10px 0;font-size:14px;">
                <span style="color:#59477d;">Recall</span>
                <b style="color:#6237bc;font-size:15px;">{metrics.get('recall_pct', '98.00%')}</b>
            </div>
            <div style="display:flex;justify-content:space-between;padding:10px 0 4px;font-size:14px;">
                <span style="color:#59477d;">F1-score</span>
                <b style="color:#6237bc;font-size:15px;">{metrics.get('f1_score_pct', '98.99%')}</b>
            </div>
        </div>
        """
        st.markdown(card_html, unsafe_allow_html=True)

        st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)
        st.markdown(
            f"""
            <div style="border:1px solid #e5dcf7;border-radius:15px;padding:15px 18px;
                        background:linear-gradient(145deg,#fcfaff,#f2ebff);font-size:13.5px;color:#261651;">
                <b>Giải thích kết quả trên tập kiểm tra 80 mẫu</b>
                <ul style="margin:8px 0 0;padding-left:18px;line-height:1.55;">
                    <li>Dự đoán đúng có bệnh (TP): {cm_info.get('tp', 49)} trên 50 mẫu có bệnh</li>
                    <li>Dự đoán đúng không bệnh (TN): {cm_info.get('tn', 30)} trên 30 mẫu không bệnh</li>
                    <li>Dự đoán nhầm có bệnh (FP): {cm_info.get('fp', 0)} mẫu</li>
                    <li>Bỏ sót bệnh (FN): {cm_info.get('fn', 1)} mẫu</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col_chart:
        st.markdown(
            '<div style="border:1px solid #e5dcf7;border-radius:17px;padding:16px 18px 8px;'
            'background:linear-gradient(145deg,#fcfaff,#f2ebff);">'
            '<h3 style="margin:0 0 8px;color:#28125e;font-size:19px;">Biểu đồ đánh giá</h3>'
            '<p style="margin:0 0 8px;font-size:13px;color:#655485;">Ma trận nhầm lẫn trên tập kiểm tra gồm 80 mẫu.</p>'
            '</div>',
            unsafe_allow_html=True,
        )
        if CM_IMAGE_PATH.exists():
            st.image(
                str(CM_IMAGE_PATH),
                caption="Ma trận nhầm lẫn trên tập kiểm tra (SVM - RBF Kernel)",
                width="stretch",
            )
        else:
            st.warning("Chưa tìm thấy ảnh Ma trận nhầm lẫn")

    st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)

    if METRICS_CSV_PATH.exists():
        st.markdown("### Bảng chỉ số đánh giá trên tập kiểm tra")
        df_metrics = pd.read_csv(METRICS_CSV_PATH)
        st.dataframe(df_metrics, width="stretch", hide_index=True)

    st.markdown(
        """
        <div style="border-left:4px solid #8d5ee9;background:#f5efff;padding:14px 18px;
                    border-radius:10px;font-size:13.5px;margin-top:12px;color:#261651;line-height:1.6;">
            <b>Nhận xét hạn chế của mô hình</b>
            <ul style="margin:6px 0 0;padding-left:18px;">
                <li>Bộ dữ liệu gồm 400 mẫu, trong đó 80 mẫu dùng để kiểm tra; kết quả chưa đủ để khẳng định hiệu quả trong thực tế lâm sàng.</li>
                <li>Dữ liệu có giá trị thiếu và mô hình vẫn có khả năng bỏ sót trường hợp có bệnh.</li>
                <li>Mô hình SVM với nhân phi tuyến RBF khó giải thích trực tiếp trọng số từng chỉ số cho bác sĩ</li>
                <li>Mô hình chỉ phân loại nhị phân có hoặc không có bệnh thận, chưa chia 5 giai đoạn bệnh và không thay thế chẩn đoán của bác sĩ</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )


tai_thong_tin_mo_hinh = doc_thong_tin
hien_thi_ve_mo_hinh = hien_mo_hinh
render_ve_mo_hinh = hien_mo_hinh
show = hien_mo_hinh


if __name__ == "__main__":
    try:
        from streamlit.runtime import exists as st_runtime_exists
        in_st = st_runtime_exists()
    except Exception:
        in_st = False

    if in_st:
        hien_mo_hinh()
    else:
        from streamlit.web import cli as stcli
        sys.argv = ["streamlit", "run", str(Path(__file__).resolve())]
        sys.exit(stcli.main())
