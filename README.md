# AIoT Blind Assist - AI Vision Module

Hệ thống thị giác máy tính hỗ trợ người khiếm thị (cảnh báo vật cản, đọc văn bản tiếng Việt, nhận diện mệnh giá tiền).

## Cài đặt môi trường
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

## Tiến độ Tuần 2 (`week2_opencv/`)
- `day6_draw_hud.py`: Vẽ 3 vùng điều hướng (Trái / Giữa / Phải), bounding box và chấm tâm vật thể.
- `day7_preprocess_image.py`: Đọc ảnh thật, resize chuẩn `640x640`, chuyển ảnh xám và lọc nhiễu `GaussianBlur`.
- `day8_webcam_fps.py`: Mở luồng webcam thời gian thực, đo FPS và kiểm tra độ sáng ROI.
- `week2_miniproject.py`: Tích hợp hoàn chỉnh webcam, HUD 3 vùng, cảnh báo vật cản trung tâm và chế độ xem tiền xử lý AI.