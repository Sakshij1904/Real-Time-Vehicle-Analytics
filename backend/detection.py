
from ultralytics import YOLO
import cv2

model = YOLO("yolov8n.pt")


def detect_vehicles(video_path):

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        print("Cannot open video")
        return

    vehicle_classes = {
        2: "Car",
        3: "Motorcycle",
        5: "Bus",
        7: "Truck"
    }

    window_name = "YOLO Vehicle Detection"

    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
    cv2.resizeWindow(window_name, 900, 600)

    print("Video Started Successfully!")

    while True:

        ret, frame = cap.read()

        if not ret:
            print("Video Finished")
            break

        results = model(frame, verbose=False)

        for result in results:

            for box in result.boxes:

                class_id = int(box.cls[0])

                if class_id in vehicle_classes:

                    name = vehicle_classes[class_id]
                    confidence = float(box.conf[0])

                    x1, y1, x2, y2 = map(
                        int, box.xyxy[0]
                    )

                    cv2.rectangle(
                        frame,
                        (x1, y1),
                        (x2, y2),
                        (0, 255, 0),
                        2
                    )

                    cv2.putText(
                        frame,
                        f"{name} {confidence:.2f}",
                        (x1, max(y1 - 10, 20)),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.6,
                        (0, 255, 0),
                        2
                    )

        height, width = frame.shape[:2]

        scale = min(900 / width, 600 / height)

        new_width = int(width * scale)
        new_height = int(height * scale)

        display_frame = cv2.resize(
            frame,
            (new_width, new_height)
        )

        cv2.imshow(window_name, display_frame)

        if cv2.waitKey(30) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    detect_vehicles("../traffic.mp4")
