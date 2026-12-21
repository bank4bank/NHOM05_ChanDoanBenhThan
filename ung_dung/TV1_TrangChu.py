import streamlit as st


def trang_chu() -> None:

    # ===== PHẦN GIỚI THIỆU =====
    st.markdown(
        """
        <div class="lux-hero">
            <h1>Nhóm 5 – Chẩn đoán bệnh thận</h1>
            <p>
                Ứng dụng sử dụng mô hình SVM (RBF Kernel)
                để hỗ trợ dự đoán bệnh thận
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ===== NÚT BẮT ĐẦU =====
    cta_col, _ = st.columns([1.15, 3.85])

    with cta_col:
        if st.button("Bắt đầu", type="primary", width="stretch"):
            st.session_state["current_page"] = "input"
            st.rerun()

    st.markdown(
        "<div style='height:18px'></div>",
        unsafe_allow_html=True,
    )

    # ===== BA THẺ ĐIỀU HƯỚNG TRANG CHỦ =====
    m1, m2, m3 = st.columns(3, gap="large")

    cards = [
        (
            m1,
            "Nhập thông tin",
            "Nhập 10 chỉ số xét nghiệm hoặc chọn dữ liệu mẫu",
            "input"
        ),
        (
            m2,
            "Mô hình Học máy",
            "Mô hình SVM đã huấn luyện",
            "model"
        ),
        (
            m3,
            "Hỗ trợ tham khảo",
            "Cung cấp khuyến nghị sức khỏe, không thay thế bác sĩ",
            "guide"
        )
    ]

    for col, title, description, page in cards:
        with col:
            st.markdown(
                f'<a class="home-card-link" '
                f'href="?page={page}" target="_self">'

                '<div class="lux-card" '
                'style="text-align:center;min-height:152px;">'

                '<div class="lux-accent-bar"></div>'

                '<div style="font-size:16.5px;font-weight:700;'
                'margin-bottom:8px;color:#131d36;">'
                f'{title} '
                '<span class="home-link-icon">🔗</span>'
                '</div>'

                '<p style="font-size:13.8px;color:#556280;'
                'line-height:1.6;margin:0;">'
                f'{description}'
                '</p>'

                '</div>'
                '</a>',
                unsafe_allow_html=True,
            )