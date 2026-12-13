import time
import cv2
import numpy as np

def run_webcam_monitor():
    # Mở webcam mặc định của MacBook (index 0)
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("[LOI] Khong the mo webcam! Kiem tra quyen Camera trong System Settings.")
        return

    print("Dang mo webcam... Bam phim 'q' tren cua so video de thoat.")
    prev_time = time.perf_counter()

    while True:
        ret, frame = cap.read()
        if not ret:
            print("[LOI] Mat tin hieu khung hinh tu camera.")
            break

        # Lật ngang khung hình như soi gương để dễ quan sát khi test trên laptop
        frame = cv2.flip(frame, 1)
        height, width, _ = frame.shape

        # 1. Xác định vùng an toàn ở chính giữa (50% chiều rộng, 50% chiều cao)
        x1, y1 = width // 4, height // 4
        x2, y2 = (width * 3) // 4, (height * 3) // 4

        # Cắt vùng ROI và đo độ sáng trung bình
        center_roi = frame[y1:y2, x1:x2]
        brightness = np.mean(center_roi)

        # Đổi màu khung cảnh báo theo độ sáng
        if brightness < 60:
            box_color = (0, 0, 255)  # Đỏ (BGR)
            status_text = f"THIEU SANG ({brightness:.0f}/255)"
        else:
            box_color = (0, 255, 0)  # Xanh lá (BGR)
            status_text = f"ANH SANG TOT ({brightness:.0f}/255)"

        # Vẽ khung vùng trung tâm và trạng thái ánh sáng
        cv2.rectangle(frame, (x1, y1), (x2, y2), box_color, 2)
        cv2.putText(
            frame, status_text, (x1, y1 - 10),
            cv2.FONT_HERSHEY_SIMPLEX, 0.6, box_color, 2
        )

        # 2. Tính và hiển thị FPS ở góc trên bên trái
        curr_time = time.perf_counter()
        dt = curr_time - prev_time
        prev_time = curr_time
        fps = 1.0 / dt if dt > 0 else 0.0

        cv2.putText(
            frame, f"FPS: {fps:.1f}", (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 255), 2
        )

        # Hiển thị luồng video trực tiếp
        cv2.imshow("AIoT Blind Assist - Live Webcam", frame)

        # Chờ 1ms; nếu bấm phím 'q' thì thoát vòng lặp
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    # Giải phóng webcam và đóng cửa sổ
    cap.release()
    cv2.destroyAllWindows()
    print("Da dong webcam an toan.")


if __name__ == "__main__":
    run_webcam_monitor()


