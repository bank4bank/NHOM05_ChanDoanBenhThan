from pathlib import Path
import sys
from typing import Any, Callable, Dict, Optional
import streamlit as st


NHAN_COT: Dict[str, str] = {
    "age": "Tuổi",
    "bp": "Huyết áp",
    "sc": "Creatinine máu",
    "al": "Albumin nước tiểu",
    "sg": "Tỷ trọng nước tiểu",
    "bgr": "Đường huyết",
    "bu": "Ure máu",
    "hemo": "Hemoglobin",
    "htn": "Tăng huyết áp",
    "dm": "Đái tháo đường",
}


def la_benh_than(pred: Any) -> bool:
    if isinstance(pred, dict):
        for k in ("label", "prediction", "ket_qua", "nhan", "class"):
            if k in pred:
                pred = pred[k]
                break

    if isinstance(pred, (list, tuple)) and len(pred) > 0:
        pred = pred[0]

    if isinstance(pred, bool):
        return pred

    if isinstance(pred, (int, float)):
        return int(pred) == 1

    text = str(pred).strip().lower()
    if text in ("ckd", "1", "true", "yes", "có bệnh thận", "co benh than", "positive"):
        return True
    if text in ("notckd", "not_ckd", "0", "false", "no", "không có bệnh thận", "khong co benh than", "negative"):
        return False

    return "ckd" in text and "not" not in text


def hien_ket_qua(
    pred: Any,
    data: Dict[str, Any],
    on_retry: Optional[Callable[[], None]] = None,
    on_model: Optional[Callable[[], None]] = None,
    labels: Optional[Dict[str, str]] = None,
) -> None:
    labels_map = labels or NHAN_COT
    is_ckd = la_benh_than(pred)

    st.markdown(
        '<hr style="border:none;height:1px;background:linear-gradient(90deg,transparent,rgba(201,169,110,0.6),transparent);margin:26px 0 18px;">',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<h2 style="margin:0 0 16px;font-size:1.5rem;font-weight:800;color:#131d36;letter-spacing:-0.015em;">Kết quả dự đoán</h2>',
        unsafe_allow_html=True,
    )

    if is_ckd:
        banner_html = """
        <div style="border:1px solid rgba(201,138,46,0.38);border-left:5px solid #c98a2e;
                    background:linear-gradient(135deg,#fffcf5 0%,#fdf2dc 100%);
                    color:#7c3f0b;border-radius:15px;padding:18px 22px;font-weight:800;
                    font-size:19px;letter-spacing:0.01em;margin-bottom:18px;
                    box-shadow:0 10px 26px rgba(147,80,20,0.08);">
            KẾT QUẢ DỰ ĐOÁN: Có bệnh thận
        </div>
        """
        advice_html = """
        <div style="border:1px solid rgba(27,42,78,0.09);border-top:3px solid #c9a96e;
                    border-radius:18px;padding:22px 24px;
                    background:linear-gradient(155deg,#ffffff 0%,#f8f7f3 100%);
                    box-shadow:0 12px 30px rgba(17,24,39,0.05);height:100%;">
            <h4 style="margin:0 0 12px;color:#131d36;font-size:16.5px;font-weight:700;">Khuyến nghị</h4>
            <ul style="padding-left:20px;margin:8px 0;color:#243356;line-height:1.75;font-size:14px;">
                <li>Nên đến cơ sở y tế để bác sĩ khám và đánh giá chuyên sâu</li>
                <li>Theo dõi huyết áp, đường huyết và ăn nhạt theo hướng dẫn y tế</li>
                <li>Không tự ý dùng thuốc hoặc thay đổi điều trị khi chưa hỏi bác sĩ</li>
            </ul>
            <div style="border-left:3.5px solid #c9a96e;background:#ffffff;
                        border-top:1px solid rgba(201,169,110,0.28);
                        border-right:1px solid rgba(201,169,110,0.28);
                        border-bottom:1px solid rgba(201,169,110,0.28);
                        padding:12px 15px;border-radius:10px;font-size:13px;
                        margin-top:16px;color:#4a5878;line-height:1.55;">
                Lưu ý: Kết quả này chỉ phục vụ học tập và tham khảo, không thay thế chẩn đoán của bác sĩ
            </div>
        </div>
        """
    else:
        banner_html = """
        <div style="border:1px solid rgba(25,135,84,0.32);border-left:5px solid #198754;
                    background:linear-gradient(135deg,#f4fcf8 0%,#e5f7ee 100%);
                    color:#0f5132;border-radius:15px;padding:18px 22px;font-weight:800;
                    font-size:19px;letter-spacing:0.01em;margin-bottom:18px;
                    box-shadow:0 10px 26px rgba(15,81,50,0.08);">
            KẾT QUẢ DỰ ĐOÁN: Không có bệnh thận
        </div>
        """
        advice_html = """
        <div style="border:1px solid rgba(27,42,78,0.09);border-top:3px solid #c9a96e;
                    border-radius:18px;padding:22px 24px;
                    background:linear-gradient(155deg,#ffffff 0%,#f8f7f3 100%);
                    box-shadow:0 12px 30px rgba(17,24,39,0.05);height:100%;">
            <h4 style="margin:0 0 12px;color:#131d36;font-size:16.5px;font-weight:700;">Khuyến nghị</h4>
            <ul style="padding-left:20px;margin:8px 0;color:#243356;line-height:1.75;font-size:14px;">
                <li>Duy trì uống đủ nước, ăn giảm muối và vận động đều đặn</li>
                <li>Kiểm tra sức khỏe và xét nghiệm định kỳ từ 6 đến 12 tháng một lần</li>
                <li>Nếu có triệu chứng bất thường hoặc bệnh nền vẫn cần gặp bác sĩ</li>
            </ul>
            <div style="border-left:3.5px solid #c9a96e;background:#ffffff;
                        border-top:1px solid rgba(201,169,110,0.28);
                        border-right:1px solid rgba(201,169,110,0.28);
                        border-bottom:1px solid rgba(201,169,110,0.28);
                        padding:12px 15px;border-radius:10px;font-size:13px;
                        margin-top:16px;color:#4a5878;line-height:1.55;">
                Lưu ý: Kết quả này chỉ phục vụ học tập và tham khảo, không thay thế chẩn đoán của bác sĩ
            </div>
        </div>
        """

    st.markdown(banner_html, unsafe_allow_html=True)

    col_left, col_right = st.columns([1.25, 1.05], gap="large")

    with col_left:
        st.markdown(advice_html, unsafe_allow_html=True)

    with col_right:
        items_html = ""
        for k, v in data.items():
            label = labels_map.get(k, k)
            items_html += (
                f'<div style="background:#f8f9fc;border:1px solid rgba(27,42,78,0.09);'
                f'border-radius:10px;padding:9px 12px;font-size:13.3px;color:#16213e;">'
                f'<b style="color:#4a5878;font-weight:600;">{label}:</b> '
                f'<span style="font-weight:700;color:#131d36;">{v}</span></div>'
            )

        summary_card_html = f"""
        <div style="border:1px solid rgba(27,42,78,0.09);border-top:3px solid #1b2a4e;
                    border-radius:18px;padding:22px 24px;background:#ffffff;
                    box-shadow:0 12px 30px rgba(17,24,39,0.05);height:100%;">
            <h4 style="margin:0 0 14px;color:#131d36;font-size:16.5px;font-weight:700;">Dữ liệu vừa nhập</h4>
            <div style="display:grid;grid-template-columns:1fr 1fr;gap:9px;">
                {items_html}
            </div>
        </div>
        """
        st.markdown(summary_card_html, unsafe_allow_html=True)

    def _default_retry() -> None:
        for key in list(st.session_state.keys()):
            if key.startswith(("input_", "form_", "pred_", "ket_qua")):
                del st.session_state[key]

    st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)
    btn_col1, _ = st.columns([1.2, 3.8])

    with btn_col1:
        st.button(
            "Thử lại",
            type="primary",
            use_container_width=True,
            key="btn_retry",
            on_click=on_retry if on_retry is not None else _default_retry,
        )


hien_thi_ket_qua = hien_ket_qua
render_ket_qua = hien_ket_qua
show = hien_ket_qua


if __name__ == "__main__":
    try:
        from streamlit.runtime import exists as st_runtime_exists
        in_st = st_runtime_exists()
    except Exception:
        in_st = False

    if in_st:
        hien_ket_qua(
            pred="ckd",
            data={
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
            },
        )
    else:
        from streamlit.web import cli as stcli
        sys.argv = ["streamlit", "run", str(Path(__file__).resolve())]
        sys.exit(stcli.main())
