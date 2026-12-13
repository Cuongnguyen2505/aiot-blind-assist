import cv2


def preprocess_for_ai(image_path, target_size=(640, 640)):
    # 1. Đọc ảnh từ ổ cứng
    img_bgr = cv2.imread(image_path)
    if img_bgr is None:
        print(f"[LOI] Khong tim thay anh tai: {image_path}")
        return

    h, w, c = img_bgr.shape
    print(f"1. Anh goc: width={w}px, height={h}px, channels={c}")

    # 2. Thay đổi kích thước về chuẩn 640x640 (Lưu ý: width trước, height sau)
    img_resized = cv2.resize(img_bgr, target_size)
    print(f"2. Sau resize: shape={img_resized.shape}")

    # 3. Chuyển sang ảnh xám (1 kênh màu) để tối ưu đo sáng / xử lý biên
    img_gray = cv2.cvtColor(img_resized, cv2.COLOR_BGR2GRAY)
    print(f"3. Sau chuyen anh xam: shape={img_gray.shape}")

    # 4. Lọc nhiễu bằng Gaussian Blur (kernel 5x5 - bắt buộc là số lẻ)
    img_blur = cv2.GaussianBlur(img_gray, (5, 5), 0)

    # 5. Lưu kết quả ra ổ cứng để mở trực tiếp trên VS Code kiểm tra
    cv2.imwrite("week2_opencv/out_resized.jpg", img_resized)
    cv2.imwrite("week2_opencv/out_gray_blur.jpg", img_blur)
    print("Da xuat 2 anh ket qua vao thu muc week2_opencv/!")


if __name__ == "__main__":
    # Dùng luôn ảnh hud_preview.jpg từ Ngày 6 (hoặc thay bằng ảnh chụp thật của bạn)
    preprocess_for_ai("week2_opencv/hud_preview.jpg")