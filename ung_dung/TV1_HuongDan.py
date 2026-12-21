from pathlib import Path
import streamlit as st

QR_PATH = Path(__file__).resolve().parent.parent / "trien_khai" / "qr_code.png"


def trang_huong_dan() -> None:
    st.markdown(
        '<h1 style="margin:0 0 18px;font-size:1.85rem;font-weight:800;color:#131d36;">Hướng dẫn</h1>',
        unsafe_allow_html=True,
    )

    col_steps, col_qr = st.columns([1.42, 0.88], gap="large")
    with col_steps:
        st.markdown(
            """
            <div class="lux-card" style="padding:26px 28px;border-top:3px solid #c9a96e;">
                <div style="display:flex;gap:16px;align-items:flex-start;padding-bottom:16px;border-bottom:1px solid rgba(27,42,78,0.08);margin-bottom:16px;">
                    <span style="background:linear-gradient(135deg,#1b2a4e,#2c4276);color:#f3e3c3;border:1px solid rgba(201,169,110,0.45);border-radius:50%;width:34px;height:34px;display:inline-grid;place-items:center;font-weight:700;font-size:14px;flex:none;box-shadow:0 4px 10px rgba(22,33,62,0.16);">1</span>
                    <div><b style="color:#131d36;font-size:15px;">Nhập hoặc chọn dữ liệu mẫu</b><br><span style="color:#556280;font-size:13.8px;line-height:1.55;">Mở trang Nhập thông tin và Kết quả, điền 10 chỉ số hoặc chọn mẫu</span></div>
                </div>
                <div style="display:flex;gap:16px;align-items:flex-start;padding-bottom:16px;border-bottom:1px solid rgba(27,42,78,0.08);margin-bottom:16px;">
                    <span style="background:linear-gradient(135deg,#1b2a4e,#2c4276);color:#f3e3c3;border:1px solid rgba(201,169,110,0.45);border-radius:50%;width:34px;height:34px;display:inline-grid;place-items:center;font-weight:700;font-size:14px;flex:none;box-shadow:0 4px 10px rgba(22,33,62,0.16);">2</span>
                    <div><b style="color:#131d36;font-size:15px;">Nhấn Dự đoán</b><br><span style="color:#556280;font-size:13.8px;line-height:1.55;">Ứng dụng kiểm tra dữ liệu đã nhập và đưa ra dự đoán bằng mô hình SVM.</span></div>
                </div>
                <div style="display:flex;gap:16px;align-items:flex-start;padding-bottom:16px;border-bottom:1px solid rgba(27,42,78,0.08);margin-bottom:16px;">
                    <span style="background:linear-gradient(135deg,#1b2a4e,#2c4276);color:#f3e3c3;border:1px solid rgba(201,169,110,0.45);border-radius:50%;width:34px;height:34px;display:inline-grid;place-items:center;font-weight:700;font-size:14px;flex:none;box-shadow:0 4px 10px rgba(22,33,62,0.16);">3</span>
                    <div><b style="color:#131d36;font-size:15px;">Xem kết quả bên dưới</b><br><span style="color:#556280;font-size:13.8px;line-height:1.55;">Đọc nhãn dự đoán, khuyến nghị và 10 chỉ số vừa nhập</span></div>
                </div>
                <div style="display:flex;gap:16px;align-items:flex-start;">
                    <span style="background:linear-gradient(135deg,#1b2a4e,#2c4276);color:#f3e3c3;border:1px solid rgba(201,169,110,0.45);border-radius:50%;width:34px;height:34px;display:inline-grid;place-items:center;font-weight:700;font-size:14px;flex:none;box-shadow:0 4px 10px rgba(22,33,62,0.16);">4</span>
                    <div><b style="color:#131d36;font-size:15px;">Nhấn Thử lại</b><br><span style="color:#556280;font-size:13.8px;line-height:1.55;">Xóa dữ liệu cũ và nhập bộ chỉ số mới để kiểm tra tiếp</span></div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
        btn_try_col, _ = st.columns([1.2, 2.8])
        with btn_try_col:
            if st.button("Thử ngay", type="primary", width="stretch"):
                st.session_state["current_page"] = "input"
                st.rerun()

    with col_qr:
        st.markdown(
            '<div class="lux-card" style="padding:22px;text-align:center;'
            'background:linear-gradient(155deg,#ffffff 0%,#f8f7f3 100%);'
            'border-top:3px solid #c9a96e;margin-bottom:12px;">'
            '<h4 style="margin:0 0 6px;font-size:16.5px;font-weight:700;color:#131d36;">Mã QR truy cập</h4>'
            '<p style="font-size:13.2px;color:#556280;margin:0;">Quét mã QR để mở ứng dụng</p>'
            '</div>',
            unsafe_allow_html=True,
        )
        if QR_PATH.exists():
            q_l, q_c, q_r = st.columns([0.15, 0.7, 0.15])
            with q_c:
                st.image(str(QR_PATH), caption="Mã QR truy cập ứng dụng", width="stretch")
        st.markdown(
            '<div class="lux-notice" style="margin-top:20px;">'
            'Ứng dụng phục vụ học tập, không thay thế việc khám, xét nghiệm và chẩn đoán của bác sĩ</div>',
            unsafe_allow_html=True,
        )
