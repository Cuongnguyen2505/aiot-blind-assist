import cv2
import numpy as np


def draw_navigation_zones(frame):
    """Vẽ 2 đường kẻ dọc chia khung hình thành 3 vùng: Trái - Giữa - Phải."""
    height, width, _ = frame.shape
    left_x = width // 3
    right_x = (width * 2) // 3

    # Vẽ 2 đường chia vùng màu vàng nhạt
    cv2.line(frame, (left_x, 0), (left_x, height), (0, 255, 255), 1)
    cv2.line(frame, (right_x, 0), (right_x, height), (0, 255, 255), 1)

    # Ghi tên từng vùng ở mép trên màn hình
    cv2.putText(frame, "TRAI", (20, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
    cv2.putText(frame, "GIUA", (left_x + 20, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
    cv2.putText(frame, "PHAI", (right_x + 20, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)


def draw_detections(frame, detections):
    """Vẽ khung bao và cảnh báo màu sắc cho từng vật cản."""
    for obj in detections:
        if obj["confidence"] < 0.7:
            continue

        x1, y1, x2, y2 = obj["bbox"]
        label = obj["label"]
        dist = obj["distance_m"]

        # Đổi màu khung theo mức độ nguy hiểm (< 0.8m là màu đỏ, ngược lại xanh lá)
        if dist < 0.8:
            color = (0, 0, 255)  # Đỏ (BGR)
            status = "NGUY HIEM"
        else:
            color = (0, 255, 0)  # Xanh lá (BGR)
            status = "AN TOAN"

        # Vẽ hình chữ nhật bao quanh vật thể
        cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
        
        # Ghi nhãn thông tin ngay phía trên khung
        text = f"{label} ({dist}m) - {status}"
        cv2.putText(frame, text, (x1, max(20, y1 - 10)), cv2.FONT_HERSHEY_SIMPLEX, 0.55, color, 2)

        # Vẽ hình tròn cảnh báo ở giữa khung hình nếu vật cản gần
        cx = (x1 + x2) // 2
        cy = (y1 + y2) // 2
        radius = 15 if dist < 0.8 else 10
        cv2.circle(frame, (cx, cy), radius, color, -1)

if __name__ == "__main__":
    # Tạo một khung hình giả lập màu xám tối (cao 480, rộng 640, 3 kênh màu BGR)
    canvas = np.full((480, 640, 3), 40, dtype=np.uint8)

    sample_detections = [
        {"label": "nguoi", "confidence": 0.93, "distance_m": 1.5, "bbox": [40, 110, 180, 420]},
        {"label": "cau_thang", "confidence": 0.89, "distance_m": 0.45, "bbox": [230, 240, 420, 460]},
        {"label": "cot_dien", "confidence": 0.82, "distance_m": 0.75, "bbox": [470, 60, 590, 450]},
    ]

    draw_navigation_zones(canvas)
    draw_detections(canvas, sample_detections)

    # Lưu ảnh kết quả ra file để kiểm tra
    output_path = "week2_opencv/hud_preview.jpg"
    cv2.imwrite(output_path, canvas)
    print(f"Da xuat anh giao dien HUD tai: {output_path}")

    # Hiển thị cửa sổ xem trực tiếp (Bấm phím bất kỳ trên cửa sổ ảnh để đóng)
    cv2.imshow("AIoT Blind Assist - HUD Preview", canvas)
    cv2.waitKey(0)
    cv2.destroyAllWindows()