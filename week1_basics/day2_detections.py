def filter_detections(detections, min_confidence=0.7):
    """Loc cac vat the co do tin cay dat nguong."""
    valid_items = []
    for item in detections:
        if item["confidence"] >= min_confidence:
            valid_items.append(item)
    return valid_items


def find_nearest_obstacle(detections):
    """Tim vat can gan nhat trong danh sach."""
    if not detections:
        return None

    nearest = detections[0]
    for item in detections:
        if item["distance_m"] < nearest["distance_m"]:
            nearest = item
    return nearest


def format_alert(obstacle):
    """Dinh dang cau canh bao tu dict vat can."""
    if obstacle is None:
        return "Khong co vat can nguy hiem"
    else:
        return f"Canh bao: {obstacle['label']} cach {obstacle['distance_m']}m"


# Du lieu gia lap tu camera / cam bien
sample_detections = [
    {"label": "nguoi", "confidence": 0.91, "distance_m": 1.6},
    {"label": "nhieu_anh_sang", "confidence": 0.42, "distance_m": 0.3},
    {"label": "cau_thang", "confidence": 0.85, "distance_m": 0.45},
    {"label": "cot_dien", "confidence": 0.78, "distance_m": 1.1},
    {"label": "la_cay", "confidence": 0.61, "distance_m": 0.6},
]

# Nhap nguong tin cay (Enter = 0.7)
raw_threshold = input("Nhap nguong tin cay (0.0 - 1.0, Enter = 0.7): ").strip()
if raw_threshold == "":
    threshold = 0.7
else:
    try:
        threshold = float(raw_threshold)
    except ValueError:
        print("Gia tri khong hop le, dung mac dinh 0.7.")
        threshold = 0.7

reliable_list = filter_detections(sample_detections, threshold)

print(f"\n=== VAT CAN CO DO TIN CAY >= {threshold} ===")
for obj in reliable_list:
    print(f"- {obj['label']}: conf={obj['confidence']}, dist={obj['distance_m']}m")

closest = find_nearest_obstacle(reliable_list)
print("\n=== CANH BAO GAN NHAT ===")
print(format_alert(closest))

