# app.py - Điều phối các module của nhóm 5
# Điều phối các module; CSS giao diện được lưu riêng trong style.css.
from pathlib import Path
from typing import Any
import streamlit as st
from TV1_TrangChu import trang_chu
from TV1_HuongDan import trang_huong_dan
from TV2_NhapThongTin import hien_thi_nhap_thong_tin, xoa_form
from TV3_XuLyDuLieu import kiem_tra_du_lieu
from TV5_KetQua import hien_ket_qua
from TV5_VeMoHinh import hien_mo_hinh

# ===== KẾ THỪA TV5: tương thích phiên bản scikit-learn =====
def _sua_tuong_thich_sklearn(model: Any) -> Any:
    """Đảm bảo mô hình SimpleImputer lưu từ scikit-learn 1.6.x chạy ổn định trên 1.7+."""
    if hasattr(model, "named_steps"):
        imp = model.named_steps.get("imputer")
        if imp is not None and not hasattr(imp, "_fill_dtype") and hasattr(imp, "_fit_dtype"):
            imp._fill_dtype = imp._fit_dtype
    return model


# ===== BỔ SUNG TÍCH HỢP: gọi đúng module TV4, không huấn luyện lại =====
@st.cache_resource
def tai_module_du_doan():
    import TV4_DuDoan as tv4
    _sua_tuong_thich_sklearn(tv4._mo_hinh)
    return tv4

# ===== GIAO DIỆN: đọc CSS từ file riêng =====
def them_css() -> None:
    duong_dan = Path(__file__).resolve().parent / "css" / "style.css"
    css = duong_dan.read_text(encoding="utf-8")
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


# =====  TV5: điều hướng; bổ sung trang Về mô hình theo phân công =====
def thanh_dieu_huong() -> None:
    if "current_page" not in st.session_state:
        st.session_state["current_page"] = "home"

    # Chỉ thay đổi bố cục thanh điều hướng, không đổi chức năng.
    with st.container(key="nhom5_nav"):
        logo, c1, c2, c3, c4 = st.columns(
            [2.5, 1, 1.75, 1, 1], gap="small", vertical_alignment="center"
        )
        with logo:
            st.markdown(
                '<div class="nhom5-brand">Nhóm 5 – Chẩn đoán bệnh thận</div>',
                unsafe_allow_html=True,
            )
        cur = st.session_state["current_page"]
        for col, ten, page in [
            (c1, "Trang chủ", "home"),
            (c2, "Nhập thông tin & Kết quả", "input"),
            (c3, "Về mô hình", "model"),
            (c4, "Hướng dẫn", "guide"),
        ]:
            with col:
                if st.button(ten, key="nav_" + page,
                             type="primary" if cur == page else "secondary",
                             width="stretch"):
                    st.session_state["current_page"] = page
                    st.rerun()


# ===== BỔ SUNG TÍCH HỢP: TV2 -> TV3 -> TV4 -> TV5 =====
def trang_nhap():
    raw = hien_thi_nhap_thong_tin()
    if raw is not None:
        st.session_state['pred_result'] = None
        st.session_state['pred_inputs'] = None
        st.session_state['form_error'] = ''
        hop_le, thong_bao, df = kiem_tra_du_lieu(raw)
        if not hop_le:
            st.session_state['form_error'] = thong_bao
            st.rerun()
        try:
            pred = tai_module_du_doan().du_doan(df)
        except Exception as loi:
            st.session_state['form_error'] = f'Không thể dự đoán: {loi}'
            st.rerun()
        st.session_state['pred_result'] = pred
        st.session_state['pred_inputs'] = raw
        st.rerun()
    if st.session_state.get('pred_result') is not None:
        hien_ket_qua(pred=st.session_state['pred_result'],
                     data=st.session_state['pred_inputs'], on_retry=xoa_form)

# ===== ĐIỀU PHỐI CÁC TRANG =====
# ===== ĐIỀU PHỐI CÁC TRANG =====
def main():
    st.set_page_config(
        page_title="Nhóm 5 – Chẩn đoán bệnh thận",
        layout="wide"
    )

    # Xử lý đường liên kết từ các thẻ trang chủ
    page_link = st.query_params.get("page")

    if page_link in ("home", "input", "model", "guide"):
        st.session_state["current_page"] = page_link

    if page_link is not None:
        del st.query_params["page"]

    # Hiển thị giao diện
    them_css()
    thanh_dieu_huong()

    page = st.session_state.get("current_page", "home")

    if page == "input":
        trang_nhap()
    elif page == "guide":
        trang_huong_dan()
    elif page == "model":
        hien_mo_hinh()
    else:
        trang_chu()


if __name__ == "__main__":
    main()