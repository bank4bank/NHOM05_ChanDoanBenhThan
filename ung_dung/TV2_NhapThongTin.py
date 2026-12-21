# Nhập thông tin: logic biểu mẫu TV2, giao diện và mẫu từ app.py TV5.
# Chỉ trả dict dữ liệu thô; TV3 kiểm tra, TV4 dự đoán, TV5 hiển thị.
from typing import Any, Dict
import streamlit as st
from html import escape
from TV3_XuLyDuLieu import kiem_tra_tung_cot, CAC_COT

MAU_1 = {
    "age": 60,
    "bp": 90,
    "sc": 3.8,
    "al": "3",
    "sg": "1.010",
    "bgr": 210.0,
    "bu": 85.0,
    "hemo": 9.5,
    "htn": "Có",
    "dm": "Có",
}

MAU_2 = {
    "age": 45,
    "bp": 80,
    "sc": 1.2,
    "al": "0",
    "sg": "1.020",
    "bgr": 110.0,
    "bu": 35.0,
    "hemo": 13.0,
    "htn": "Không",
    "dm": "Không",
}

MAU_3 = {
    "age": 65,
    "bp": 90,
    "sc": 13.5,
    "al": "4",
    "sg": "1.010",
    "bgr": 172.0,
    "bu": 82.0,
    "hemo": 8.8,
    "htn": "Có",
    "dm": "Có",
}

MAU_4 = {
    "age": 44,
    "bp": 60,
    "sc": 0.5,
    "al": "0",
    "sg": "1.020",
    "bgr": 95.0,
    "bu": 46.0,
    "hemo": 15.0,
    "htn": "Không",
    "dm": "Không",
}

MAU_5 = {
    "age": 72,
    "bp": 90,
    "sc": 2.2,
    "al": "1",
    "sg": "1.025",
    "bgr": 323.0,
    "bu": 40.0,
    "hemo": 12.6,
    "htn": "Không",
    "dm": "Có",
}

MAU_6 = {
    "age": 60,
    "bp": 80,
    "sc": 0.5,
    "al": "0",
    "sg": "1.025",
    "bgr": 81.0,
    "bu": 15.0,
    "hemo": 15.0,
    "htn": "Không",
    "dm": "Không",
}

MAU_7 = {
    "age": 56,
    "bp": 90,
    "sc": 6.7,
    "al": "2",
    "sg": "1.015",
    "bgr": 129.0,
    "bu": 107.0,
    "hemo": 9.1,
    "htn": "Có",
    "dm": "Không",
}

MAU_8 = {
    "age": 58,
    "bp": 80,
    "sc": 1.1,
    "al": "0",
    "sg": "1.025",
    "bgr": 131.0,
    "bu": 18.0,
    "hemo": 15.8,
    "htn": "Không",
    "dm": "Không",
}

MAU_9 = {
    "age": 68,
    "bp": 90,
    "sc": 2.5,
    "al": "0",
    "sg": "1.010",
    "bgr": 238.0,
    "bu": 57.0,
    "hemo": 9.8,
    "htn": "Có",
    "dm": "Có",
}

MAU_10 = {
    "age": 34,
    "bp": 60,
    "sc": 2.2,
    "al": "0",
    "sg": "1.020",
    "bgr": 117.0,
    "bu": 28.0,
    "hemo": "",
    "htn": "Không",
    "dm": "Không",
}

DANH_SACH_MAU = [
    ("Mẫu 1", MAU_1),
    ("Mẫu 2", MAU_2),
    ("Mẫu 3", MAU_3),
    ("Mẫu 4", MAU_4),
    ("Mẫu 5", MAU_5),
    ("Mẫu 6", MAU_6),
    ("Mẫu 7", MAU_7),
    ("Mẫu 8", MAU_8),
    ("Mẫu 9", MAU_9),
    ("Mẫu 10", MAU_10),
]


def khoi_tao_form() -> None:
    mac_dinh = {
        "form_age": "",
        "form_bp": "",
        "form_sc": "",
        "form_al": "",
        "form_sg": "",
        "form_bgr": "",
        "form_bu": "",
        "form_hemo": "",
        "form_htn": "",
        "form_dm": "",
        "form_mau_dang_chon": "",
        "form_da_kiem_tra": False,
        "form_error": "",
        "pred_result": None,
        "pred_inputs": None,
    }
    for k, v in mac_dinh.items():
        if k not in st.session_state:
            st.session_state[k] = v


def dien_mau(mau: Dict[str, Any], ten: str) -> None:
    st.session_state["form_age"] = str(mau["age"])
    st.session_state["form_bp"] = str(mau["bp"])
    st.session_state["form_sc"] = str(mau["sc"])
    st.session_state["form_al"] = str(mau["al"])
    st.session_state["form_sg"] = str(mau["sg"])
    st.session_state["form_bgr"] = str(mau["bgr"])
    st.session_state["form_bu"] = str(mau["bu"])
    st.session_state["form_hemo"] = str(mau["hemo"])
    st.session_state["form_htn"] = str(mau["htn"])
    st.session_state["form_dm"] = str(mau["dm"])
    st.session_state["form_mau_dang_chon"] = ten
    st.session_state["form_da_kiem_tra"] = False
    st.session_state["form_error"] = ""
    st.session_state["pred_result"] = None
    st.session_state["pred_inputs"] = None


def xoa_form() -> None:
    for field in ("age", "bp", "sc", "al", "sg", "bgr", "bu", "hemo", "htn", "dm"):
        st.session_state[f"form_{field}"] = ""
    st.session_state["form_mau_dang_chon"] = ""
    st.session_state["form_da_kiem_tra"] = False
    st.session_state["form_error"] = ""
    st.session_state["pred_result"] = None
    st.session_state["pred_inputs"] = None


def _da_sua():
    st.session_state['pred_result'] = None
    st.session_state['pred_inputs'] = None
    st.session_state['form_error'] = ''
    st.session_state['form_mau_dang_chon'] = ''


def hien_thi_nhap_thong_tin():
    khoi_tao_form()
    st.markdown(
        """
        <div class="page-intro">
            <h1>Nhập thông tin xét nghiệm</h1>
            <p>Nhập 10 đặc trưng hoặc chọn dữ liệu mẫu, sau đó nhấn Dự đoán để xem kết quả bên dưới.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col_sample, col_form = st.columns([0.95, 2.45], gap="large")

    with col_sample, st.container(key="nhom5_sample"):
        st.markdown(
            '<div class="panel-heading"><h3>Dữ liệu mẫu</h3>'
            '<p>Chọn một bộ dữ liệu để tự động điền các ô bên phải.</p></div>',
            unsafe_allow_html=True,
        )
        for i in range(0, len(DANH_SACH_MAU), 2):
            sc1, sc2 = st.columns(2, gap="small")
            ten1, mau1 = DANH_SACH_MAU[i]
            with sc1:
                st.button(
                    ten1,
                    width="stretch",
                    key=f"btn_sample_{i + 1}",
                    on_click=dien_mau,
                    args=(mau1, ten1),
                )
            if i + 1 < len(DANH_SACH_MAU):
                ten2, mau2 = DANH_SACH_MAU[i + 1]
                with sc2:
                    st.button(
                        ten2,
                        width="stretch",
                        key=f"btn_sample_{i + 2}",
                        on_click=dien_mau,
                        args=(mau2, ten2),
                    )

        st.markdown(
            '<div class="lux-notice">Dữ liệu mẫu dùng để trải nghiệm. '
            'Kết quả do mô hình học máy dự đoán, không gán sẵn.</div>',
            unsafe_allow_html=True,
        )

    with col_form, st.container(key="nhom5_form"):
        # Chỉ hiện tên mẫu nếu chưa thay đổi dữ liệu của mẫu.
        ten_mau = st.session_state.get("form_mau_dang_chon", "")
        nhan_mau = (
            f'<span class="form-sample-label">Dữ liệu {escape(ten_mau.lower())}</span>'
            if ten_mau else ""
        )
        st.markdown(
            '<div class="form-title-row"><h3>Thông tin xét nghiệm</h3>'
            + nhan_mau + '</div>',
            unsafe_allow_html=True,
        )

        # kiểm tra toàn bộ trường sau lần bấm Dự đoán đầu tiên.
        raw_hien_tai = {cot: st.session_state.get(f"form_{cot}", "") for cot in CAC_COT}
        loi = kiem_tra_tung_cot(raw_hien_tai) if st.session_state.get("form_da_kiem_tra") else {}

        # Mỗi hàng có 2 ô: thông báo nằm ngay dưới ô sai tương ứng.
        # Giữ nguyên 10 đặc trưng, danh sách lựa chọn và ví dụ ban đầu.
        fields = [
            ("age", "Tuổi", "Ví dụ: 45", None),
            ("bp", "Huyết áp", "Ví dụ: 80", None),
            ("sc", "Creatinine máu", "Ví dụ: 1.2", None),
            ("al", "Albumin nước tiểu", "", ["", "0", "1", "2", "3", "4", "5"]),
            ("sg", "Tỷ trọng nước tiểu", "", ["", "1.005", "1.010", "1.015", "1.020", "1.025"]),
            ("bgr", "Đường huyết", "Ví dụ: 110", None),
            ("bu", "Ure máu", "Ví dụ: 35", None),
            ("hemo", "Hemoglobin", "Ví dụ: 13", None),
            ("htn", "Tăng huyết áp", "", ["", "Không", "Có"]),
            ("dm", "Đái tháo đường", "", ["", "Không", "Có"]),
        ]
        raw_data = {}
        for i in range(0, len(fields), 2):
            cols = st.columns(2)
            for col, (cot, nhan, vi_du, options) in zip(cols, fields[i:i + 2]):
                with col:
                    if options is None:
                        raw_data[cot] = st.text_input(
                            nhan, key=f"form_{cot}", on_change=_da_sua, placeholder=vi_du
                        )
                    else:
                        raw_data[cot] = st.selectbox(
                            nhan, options=options, key=f"form_{cot}", on_change=_da_sua,
                            format_func=lambda x: "Chọn" if x == "" else x,
                        )
                    if cot in loi:
                        message = loi[cot]
                        if message.startswith("Vui lòng nhập đầy đủ:"):
                            message = "Vui lòng nhập hoặc chọn thông tin."
                        st.markdown(
                            f'<div class="form-field-error" role="alert">{escape(message)}</div>',
                            unsafe_allow_html=True,
                        )

        # Chỉ giữ thông báo lỗi chung nếu không phải lỗi của từng trường.
        loi_chung = st.session_state.get("form_error", "")
        if loi_chung and loi_chung not in loi.values():
            st.error(loi_chung)

        b1, b2, _ = st.columns([1.2, 1.2, 2.0])
        with b1:
            predict_clicked = st.button("Dự đoán", type="primary", width="stretch")
        with b2:
            st.button("Xóa thông tin", width="stretch", on_click=xoa_form)

        if predict_clicked:
            st.session_state["form_da_kiem_tra"] = True
            return {cot: raw_data[cot] for cot in CAC_COT}
    return None
