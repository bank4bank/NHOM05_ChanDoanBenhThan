from pathlib import Path
import streamlit as st


def trang_chu() -> None:

    # ===== CSS TRANG CHỦ =====
    st.markdown("""
    <style>

    .st-key-tv1_banner {
        background: linear-gradient(125deg, #f4edff, #ffffff 75%);
        border: 1px solid #ded1f4;
        border-top: 4px solid #8757df;
        border-radius: 22px;
        padding: 35px 32px;
        box-shadow: 0 12px 35px rgba(59, 30, 119, 0.08);
        margin-bottom: 10px;
    }

    .tv1-tieu-de {
        font-size: clamp(28px, 2.8vw, 40px);
        font-weight: 800;
        color: #281b46;
        line-height: 1.3;
        margin-bottom: 15px;
    }

    .tv1-mo-ta {
        font-size: 17px;
        color: #556280;
        line-height: 1.6;
    }

    /* Hình minh họa quả thận */
    .st-key-tv1_banner [data-testid="stImage"] {
        display: flex;
        justify-content: center;
        align-items: center;
        width: 100%;
    }

    .st-key-tv1_banner [data-testid="stImage"] img {
        width: 100% !important;
        height: 180px !important;
        object-fit: contain;
        background: transparent;
    }

    .st-key-tv1_banner div.stButton > button {
        min-height: 54px;
        border-radius: 12px;
        padding: 12px 16px;
        width: 100%;
    }

    .st-key-tv1_banner div.stButton > button p {
        font-size: 18px !important;
        font-weight: 700 !important;
        color: white !important;
        text-align: center;
    }

    .tv1-gioithieu {
        width: 100%;
        color: #556280;
        text-align: left;
        margin-top: 8px;
        margin-bottom: 22px;
    }

    .tv1-gioithieu h3 {
        font-size: 22px !important;
        font-weight: 700 !important;
        color: #131d36 !important;
        margin: 0 0 12px 0;
        padding: 0;
    }

    .tv1-gioithieu p {
        font-size: 17px !important;
        color: #556280 !important;
        line-height: 1.75 !important;
        margin: 0 0 16px 0;
        text-align: left;
    }

    .tv1-gioithieu strong {
        font-weight: 700;
        color: #283653;
    }

    .tv1-luuy {
        border-left: 4px solid #d5d5d5;
        padding: 3px 0 3px 20px;
        margin-top: 22px;
        margin-bottom: 8px;
        font-size: 17px;
        color: #556280;
        line-height: 1.75;
        text-align: left;
    }

    .tv1-luuy strong {
        font-weight: 700;
        color: #283653;
    }

    /* Giao diện điện thoại */
    @media (max-width: 768px) {

        .st-key-tv1_banner {
            padding: 22px 18px;
            border-radius: 18px;
        }

        .st-key-tv1_banner [data-testid="stHorizontalBlock"] {
            display: flex !important;
            flex-direction: column !important;
            gap: 16px !important;
        }

        .st-key-tv1_banner [data-testid="stColumn"] {
            width: 100% !important;
            min-width: 0 !important;
            flex: 1 1 auto !important;
        }

        .tv1-tieu-de {
            font-size: 26px;
            text-align: center;
            margin-bottom: 12px;
        }

        .tv1-mo-ta {
            font-size: 16px;
            text-align: center;
        }

        /* Kích thước ảnh thận trên điện thoại */
        .st-key-tv1_banner [data-testid="stImage"] img {
            height: 130px !important;
            object-fit: contain;
        }

        .st-key-tv1_banner div.stButton > button {
            min-height: 48px;
            width: 100%;
        }

        .st-key-tv1_banner div.stButton > button p {
            font-size: 16px !important;
        }

        .tv1-gioithieu {
            margin-top: 6px;
            margin-bottom: 16px;
        }

        .tv1-gioithieu h3 {
            font-size: 20px !important;
            margin-bottom: 10px;
        }

        .tv1-gioithieu p {
            font-size: 16px !important;
            line-height: 1.65 !important;
            margin-bottom: 14px;
        }

        .tv1-luuy {
            font-size: 16px;
            line-height: 1.65;
            padding-left: 14px;
            margin-top: 16px;
        }
    }

    </style>
    """, unsafe_allow_html=True)

    # ===== BANNER TRANG CHỦ =====
    with st.container(key="tv1_banner"):

        col_trai, col_giua, col_phai = st.columns(
            [2.6, 1.2, 1.15],
            gap="medium",
            vertical_alignment="center"
        )

        # ===== TIÊU ĐỀ =====
        with col_trai:
            st.markdown(
                """
                <div class="tv1-tieu-de">
                    Nhóm 5 – Chẩn đoán bệnh thận
                </div>
                <div class="tv1-mo-ta">
                    Ứng dụng sử dụng mô hình SVM (RBF Kernel)
                    để hỗ trợ dự đoán bệnh thận
                </div>
                """,
                unsafe_allow_html=True,
            )

        # ===== HÌNH ẢNH QUẢ THẬN =====
        with col_giua:
            anh_than = Path(__file__).resolve().parent / "than.png"

            if anh_than.is_file():
                st.image(
                    str(anh_than),
                    width="stretch"
                )

        # ===== NÚT BẮT ĐẦU CHẨN ĐOÁN =====
        with col_phai:
            if st.button(
                "Bắt đầu chẩn đoán",
                type="primary",
                width="stretch",
                key="tv1_bat_dau"
            ):
                st.session_state["current_page"] = "input"
                st.rerun()

    # ===== GIỚI THIỆU PHẦN MỀM =====
    st.markdown(
        """
        <div class="tv1-gioithieu">
            <h3>Giới thiệu phần mềm</h3>
            <p>
                Phần mềm hỗ trợ chẩn đoán bệnh thận mạn tính (CKD)
                được phát triển bởi Nhóm 5 thông qua việc ứng dụng
                các kỹ thuật Học máy (Machine Learning) trong lĩnh vực y tế.
            </p>
            <p>
                Ứng dụng sử dụng mô hình
                <strong>Support Vector Machine (SVM) với RBF Kernel</strong>
                để phân tích 10 đặc trưng đầu vào, từ đó hỗ trợ
                dự đoán khả năng mắc bệnh thận mạn tính.
            </p>
            <p>
                Người dùng có thể nhập các chỉ số xét nghiệm hoặc
                sử dụng dữ liệu mẫu để trải nghiệm quá trình dự đoán,
                xem kết quả và tham khảo các khuyến nghị sức khỏe.
            </p>
            <div class="tv1-luuy">
                <strong>Lưu ý:</strong>
                Phần mềm được xây dựng phục vụ mục đích học tập
                và nghiên cứu, không thay thế việc khám, xét nghiệm
                và chẩn đoán của bác sĩ.
            </div>
        </div>
        """,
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
