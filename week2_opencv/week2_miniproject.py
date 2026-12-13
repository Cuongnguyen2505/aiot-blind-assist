import time
import cv2
import numpy as np


def check_lighting(frame):
    """Đo độ sáng trung bình ở 50% vùng trung tâm khung hình (ROI)."""
    h, w, _ = frame.shape
    roi = frame[h // 4 : (h * 3) // 4, w // 4 : (w * 3) // 4]
    brightness = float(np.mean(roi))
    is_low_light = brightness < 60.0
    return brightness, is_low_light


def draw_hud_zones(frame):
    """Vẽ 2 vạch chia 3 vùng điều hướng: TRAI - GIUA - PHAI."""
    h, w, _ = frame.shape
    left_x = w // 3
    right_x = (w * 2) // 3

    cv2.line(frame, (left_x, 0), (left_x, h), (0, 255, 255), 1)
    cv2.line(frame, (right_x, 0), (right_x, h), (0, 255, 255), 1)

    cv2.putText(frame, "TRAI", (20, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
    cv2.putText(frame, "GIUA (VUNG AN TOAN)", (left_x + 15, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.65, (0, 255, 255), 2)
    cv2.putText(frame, "PHAI", (right_x + 20, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
    return left_x, right_x


def draw_obstacle_alert(frame, bbox, label, left_x, right_x):
    """Vẽ khung vật cản, chấm tâm và bật cảnh báo đỏ nếu vật đi vào vùng GIUA."""
    x1, y1, x2, y2 = bbox
    cx = (x1 + x2) // 2
    cy = (y1 + y2) // 2

    # Kiểm tra tâm vật cản có nằm trong vùng trung tâm [left_x, right_x] không
    if left_x <= cx <= right_x:
        color = (0, 0, 255)  # Đỏ (BGR)
        status = "CANH BAO: VAT CAN GIUA!"
        # Vẽ thêm banner cảnh báo nổi bật ở đáy màn hình
        h, w, _ = frame.shape
        cv2.rectangle(frame, (0, h - 45), (w, h), (0, 0, 255), -1)
        cv2.putText(
            frame, "CANH BAO: PHAT HIEN VAT CAN PHIA TRUOC!",
            (30, h - 15), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (255, 255, 255), 2
        )
    else:
        color = (0, 255, 0)  # Xanh lá (BGR)
        status = f"{label} - An toan"

    cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
    cv2.circle(frame, (cx, cy), 5, color, -1)
    cv2.putText(frame, status, (x1, max(25, y1 - 10)), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)


def run_week2_miniproject():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("[LOI] Khong mo duoc webcam MacBook.")
        return

    print("=== AIoT BLIND ASSIST - WEEK 2 MINI-PROJECT ===")
    print("Phim 'b': Bat/Tat che do xem anh xam + loc nhieu (AI Preprocessing)")
    print("Phim 'q': Thoat chuong trinh")

    prev_time = time.perf_counter()
    show_ai_preprocess = False

    # Biến giả lập vật cản di chuyển ngang qua khung hình
    obs_x = 40
    obs_speed = 6
    obs_width, obs_height = 140, 200

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        h, w, _ = frame.shape

        # 1. Kiểm tra ánh sáng vùng trung tâm
        brightness, is_low_light = check_lighting(frame)

        # 2. Nếu bật chế độ xem tiền xử lý AI (Ngày 7): Resize -> Gray -> GaussianBlur
        if show_ai_preprocess:
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            blurred = cv2.GaussianBlur(gray, (5, 5), 0)
            # Chuyển ngược về 3 kênh để vẽ chữ màu lên được
            display_frame = cv2.cvtColor(blurred, cv2.COLOR_GRAY2BGR)
            mode_label = "MODE: AI PREPROCESS (GRAY + BLUR)"
        else:
            display_frame = frame.copy()
            mode_label = "MODE: LIVE HUD"

        # 3. Vẽ 3 vùng điều hướng
        left_x, right_x = draw_hud_zones(display_frame)

        # 4. Cập nhật tọa độ vật cản giả lập di chuyển qua lại để test cảnh báo
        obs_x += obs_speed
        if obs_x + obs_width >= w - 20 or obs_x <= 20:
            obs_speed = -obs_speed
        sim_bbox = (obs_x, h // 2 - obs_height // 2, obs_x + obs_width, h // 2 + obs_height // 2)

        draw_obstacle_alert(display_frame, sim_bbox, "nguoi", left_x, right_x)

        # 5. Tính FPS và hiển thị thông số hệ thống ở góc dưới bên trái
        curr_time = time.perf_counter()
        fps = 1.0 / max(curr_time - prev_time, 1e-6)
        prev_time = curr_time

        light_color = (0, 0, 255) if is_low_light else (0, 255, 0)
        cv2.putText(display_frame, f"FPS: {fps:.1f} | {mode_label}", (20, 70), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)
        cv2.putText(display_frame, f"Do sang ROI: {brightness:.0f}/255", (20, 100), cv2.FONT_HERSHEY_SIMPLEX, 0.6, light_color, 2)

        cv2.imshow("AIoT Blind Assist - Week 2 Final", display_frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord("q"):
            break
        elif key == ord("b"):
            show_ai_preprocess = not show_ai_preprocess

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run_week2_miniproject()