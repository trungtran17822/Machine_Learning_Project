import cv2
from ultralytics import YOLO

# 1. Tải mô hình YOLOv8 phiên bản Nano (nhẹ, chạy nhanh trên laptop thường)
model = YOLO('yolov8n.pt')

# 2. Mở Camera (số 0 thường là camera mặc định của laptop)
cap = cv2.VideoCapture(0)

print("Đang chạy... Nhấn 'q' để thoát bro nhé!")

while cap.isOpened():
    # Đọc từng khung hình từ camera
    success, frame = cap.read()

    if success:
        # 3. Chạy mô hình nhận diện trên khung hình này
        # stream=True giúp xử lý video mượt hơn
        results = model(frame, stream=True)

        # 4. Vẽ kết quả lên khung hình
        for r in results:
            annotated_frame = r.plot()

        # 5. Hiển thị cửa sổ video
        cv2.imshow("YOLOv8 Real-time Detection", annotated_frame)

        # Nhấn phím 'q' để thoát
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    else:
        break

# Giải phóng tài nguyên
cap.release()
cv2.destroyAllWindows()