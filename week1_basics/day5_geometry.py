def get_box_center(bbox):
    """Tính tọa độ tâm (cx, cy) từ bounding box [x1, y1, x2, y2]."""
    x1, y1, x2, y2 = bbox
    cx = (x1 + x2) / 2
    cy = (y1 + y2) / 2
    return cx, cy


def get_box_area(bbox):
    """Tính diện tích (pixel^2) của vật thể — vật càng gần thì diện tích càng lớn."""
    x1, y1, x2, y2 = bbox
    width = max(0, x2 - x1)
    height = max(0, y2 - y1)
    return width * height


def get_horizontal_direction(cx, frame_width=640):
    """Xác định hướng vật cản dựa vào trục ngang của camera (chia 3 vùng)."""
    left_boundary = frame_width / 3
    right_boundary = (frame_width * 2) / 3

    if cx < left_boundary:
        return "BEN TRAI"
    elif cx > right_boundary:
        return "BEN PHAI"
    else:
        return "CHINH GIUA"