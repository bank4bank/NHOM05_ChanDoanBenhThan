from pathlib import Path
import socket
import sys
import qrcode


BASE_DIR = Path(__file__).resolve().parent
OUTPUT_QR = BASE_DIR / "qr_code.png"

def lay_ip_lan() -> str:
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "localhost"


ip_lan = lay_ip_lan
lay_ip = lay_ip_lan


def tao_ma_qr(url: str, output_path: Path = OUTPUT_QR) -> Path:
    qr = qrcode.QRCode(
        version=2,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=3,
    )
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(output_path)
    return output_path


tao_qr = tao_ma_qr


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1].strip():
        target_url = sys.argv[1].strip()
    else:
        lan_ip = lay_ip_lan()
        target_url = f"http://{lan_ip}:8501"

    saved_path = tao_ma_qr(target_url)
    print(f"Đã tạo mã QR trắng đen cho URL: {target_url}")
    print(f"Đã lưu tại: {saved_path}")
