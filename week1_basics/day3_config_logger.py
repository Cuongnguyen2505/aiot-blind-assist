import json
from datetime import datetime


def load_config(filepath):
    """Đọc file cấu hình JSON. Nếu thiếu file thì dùng cấu hình mặc định."""
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"[CANH BAO] Khong tim thay {filepath}, dung cau hinh mac dinh.")
        return {
            "device_name": "Default-Device",
            "min_confidence": 0.7,
            "danger_distance_m": 1.0,
            "log_file": "week1_basics/alert_history.log",
        }



def log_alert(log_path, message):
    """Ghi nối tiếp cảnh báo kèm dấu thời gian vào file log."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {message}\n")


def process_frame(detections, config):
    min_conf = config["min_confidence"]
    danger_dist = config["danger_distance_m"]
    log_path = config["log_file"]

    print(f"=== KHOI DONG {config['device_name']} ===")
    print(f"Nguong tin cay >= {min_conf} | Khoang cach nguy hiem < {danger_dist}m\n")
    cnt = 0
    for obj in detections:
        if obj["confidence"] < min_conf:
            continue  # Bỏ qua vật thể nhận diện mờ / nhiễu

        label = obj["label"]
        dist = obj["distance_m"]

        if dist < danger_dist:
            alert_msg = f"NGUY HIEM: {label} cach {dist}m (conf={obj['confidence']})"
            print(f"[PHAT LOA] {alert_msg}")
            log_alert(log_path, alert_msg)
            cnt += 1
        else:
            print(f"[AN TOAN]  {label} cach {dist}m")
    print(f"Trong log_frame co tong so lan phat hien nguy hiem: {cnt}")


if __name__ == "__main__":
    # Dữ liệu giả lập từ camera AI gửi về trong 1 khung hình
    frame_detections = [
        {"label": "nguoi", "confidence": 0.92, "distance_m": 1.5},
        {"label": "cau_thang", "confidence": 0.86, "distance_m": 0.45},
        {"label": "nhieu_anh_sang", "confidence": 0.40, "distance_m": 0.2},
        {"label": "cot_dien", "confidence": 0.79, "distance_m": 0.7},
    ]

    cfg = load_config("week1_basics/config.json")
    process_frame(frame_detections, cfg)
    print(f"\nDa luu lich su nguy hiem vao: {cfg['log_file']}")


