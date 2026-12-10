from day5_geometry import get_box_area, get_box_center, get_horizontal_direction

def analyze_scene(detections, frame_width=640, frame_height=480):
    print(f"=== PHAN TICH KHUNG HINH ({frame_width}px) ===\n")

    for obj in detections:
        if obj["confidence"] < 0.7:
            continue

        label = obj["label"]
        bbox = obj["bbox"]  # [x1, y1, x2, y2]

        cx, cy = get_box_center(bbox)
        area = get_box_area(bbox)
        direction = get_horizontal_direction(cx, frame_width)
        ratio = (area / (frame_width * frame_height)) * 100

        print(f"Vat the: {label:<12} | Tâm: ({cx:.0f}, {cy:.0f}) | Dien tich: {area} px^2")
        print(f"  -> Huong dan: Co {label} o phia {direction}")
        if ratio > 15:
            print(f"  [CANH BAO] {label} chiem {ratio:.1f}% khung hinh, co the rat gan!")
        print()


if __name__ == "__main__":
    # Dữ liệu giả lập chuẩn đầu ra của mô hình AI nhận diện vật thể
    ai_outputs = [
        {"label": "nguoi", "confidence": 0.93, "bbox": [50, 100, 180, 420]},
        {"label": "cau_thang", "confidence": 0.89, "bbox": [220, 250, 440, 470]},
        {"label": "cot_dien", "confidence": 0.82, "bbox": [500, 40, 580, 460]},
        {"label": "bong_mo", "confidence": 0.41, "bbox": [300, 300, 350, 350]},
    ]

    analyze_scene(ai_outputs, frame_width=640, frame_height=480)



