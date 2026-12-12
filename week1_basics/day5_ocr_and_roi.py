import numpy as np

def clean_ocr_for_tts(raw_ocr_results, min_conf=0.6):
    """Làm sạch văn bản thô từ PaddleOCR trước khi đưa vào Piper TTS."""
    valid_phrases = []
    for text, conf in raw_ocr_results:
        if conf < min_conf:
            continue
        # Xóa khoảng trắng thừa hai đầu và rút gọn dấu cách ở giữa
        cleaned = " ".join(text.strip().split())
        # Bỏ qua nếu chuỗi rỗng hoặc không chứa chữ cái/số nào
        if any(ch.isalnum() for ch in cleaned):
            valid_phrases.append(cleaned)
    return " - ".join(valid_phrases)


def check_center_brightness(frame):
    """Cắt 50% vùng trung tâm khung hình (ROI) và đo độ sáng trung bình."""
    height, width, _ = frame.shape
    y1, y2 = height // 4, (height * 3) // 4
    x1, x2 = width // 4, (width * 3) // 4

    # Slicing mảng NumPy: [hàng_bắt_đầu:hàng_kết_thúc, cột_bắt_đầu:cột_kết_thúc]
    center_roi = frame[y1:y2, x1:x2]
    avg_brightness = np.mean(center_roi)
    return center_roi.shape, avg_brightness


if __name__ == "__main__":
    # 1. Test làm sạch chuỗi biển hiệu
    sample_ocr = [
        ("  PHONG   204  ", 0.92),
        ("###...", 0.35),
        ("  KHOA   CNTT   HUST ", 0.88),
        ("Tang 2  ", 0.81),
    ]
    speech_text = clean_ocr_for_tts(sample_ocr)
    print(f"Van ban doc loa (TTS): {speech_text}")

    # 2. Test cắt ROI và đo sáng trên ma trận ảnh giả lập 640x480
    dark_frame = np.random.randint(0, 80, (480, 640, 3), dtype=np.uint8)
    roi_shape, brightness = check_center_brightness(dark_frame)
    print(f"Kich thuoc vung ROI: {roi_shape} | Do sang TB: {brightness:.1f}/255")
    if brightness < 60:
        print("[CANH BAO] Moi truong thieu sang, do chinh xac AI co the giam!")





