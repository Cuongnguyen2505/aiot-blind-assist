import json
from datetime import datetime


class BlindAssistSystem:
    def __init__(self, config_path):
        """Khởi tạo hệ thống: đọc config 1 lần duy nhất và đặt các bộ đếm ban đầu."""
        self.config = self._load_config(config_path)
        self.device_name = self.config["device_name"]
        self.min_conf = self.config["min_confidence"]
        self.danger_dist = self.config["danger_distance_m"]
        self.log_path = self.config["log_file"]

        # Trạng thái lưu trữ xuyên suốt quá trình thiết bị hoạt động
        self.frame_count = 0
        self.total_alerts = 0
        self.last_alert_label = ""



        print(f"=== KHOI DONG HE THONG: {self.device_name} ===")
        print(f"Cau hinh: conf >= {self.min_conf} | nguy hiem < {self.danger_dist}m\n")

    def _load_config(self, filepath):
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"[CANH BAO] Khong tim thay {filepath}, dung cau hinh mac dinh.")
            return {
                "device_name": "Default-Device",
                "min_confidence": 0.7,
                "danger_distance_m": 0.8,
                "log_file": "week1_basics/alert_history.log",
            }

    def _write_log(self, message):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(self.log_path, "a", encoding="utf-8") as f:
            f.write(f"[{timestamp}] {message}\n")

    def process_frame(self, detections):
        """Xử lý danh sách vật thể trong 1 khung hình camera."""
        self.frame_count += 1
        print(f"--- Frame #{self.frame_count} ---")

        for obj in detections:
            if obj["confidence"] < self.min_conf:
                continue

            label = obj["label"]
            dist = obj["distance_m"]

            if dist < self.danger_dist:
                if label == self.last_alert_label:
                    print(f"  [BO QUA - TRUNG LAP] {label}")
                else:
                    self.total_alerts += 1
                    self.last_alert_label = label
                    alert_msg = f"NGUY HIEM: {label} cach {dist}m (conf={obj['confidence']})"
                    print(f"  [PHAT LOA] {alert_msg}")
                    self._write_log(alert_msg)
            else:
                print(f"  [AN TOAN]  {label} cach {dist}m")

    def print_summary(self):
        """In báo cáo tổng kết trước khi tắt thiết bị."""
        print("\n=== TONG KET PHIEN HOAT DONG ===")
        print(f"Tong so khung hinh da xu ly: {self.frame_count}")
        print(f"Tong so canh bao nguy hiem:  {self.total_alerts}")


if __name__ == "__main__":
    # Tạo 1 đối tượng thiết bị từ bản thiết kế BlindAssistSystem
    assistant = BlindAssistSystem("week1_basics/config.json")

    # Giả lập camera gửi liên tiếp 3 khung hình (3 giây hoạt động)
    video_stream = [
        [
            {"label": "nguoi", "confidence": 0.92, "distance_m": 1.8},
            {"label": "nhieu_anh_sang", "confidence": 0.35, "distance_m": 0.2},
        ],
        [
            {"label": "nguoi", "confidence": 0.94, "distance_m": 1.1},
            {"label": "cau_thang", "confidence": 0.88, "distance_m": 0.65},
        ],
        [
            {"label": "cau_thang", "confidence": 0.91, "distance_m": 0.4},
            {"label": "cot_dien", "confidence": 0.81, "distance_m": 0.75},
        ],
    ]

    for frame in video_stream:
        assistant.process_frame(frame)
    assistant.print_summary()


