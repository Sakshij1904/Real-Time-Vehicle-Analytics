
from ultralytics import YOLO
import cv2
from database import save_vehicle

model = YOLO("yolov8n.pt")


def track_vehicles(video_path):

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        print("Error: Cannot open video")
        return

    vehicle_classes = {
        2: "Car",
        3: "Motorcycle",
        5: "Bus",
        7: "Truck"
    }

    counted_ids = set()

    counts = {
        "Car": 0,
        "Motorcycle": 0,
        "Bus": 0,
        "Truck": 0
    }

    window_name = "Vehicle Tracking"

    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
    cv2.resizeWindow(window_name, 900, 600)

    print("Vehicle Tracking Started!")

    while True:

        ret, frame = cap.read()

        if not ret:
            print("Video Finished")
            break

        results = model.track(
            frame,
            persist=True,
            tracker="bytetrack.yaml",
            classes=[2, 3, 5, 7],
            verbose=False
        )

        for result in results:

            if result.boxes is None or result.boxes.id is None:
                continue

            boxes = result.boxes
            track_ids = boxes.id.int().cpu().tolist()
            class_ids = boxes.cls.int().cpu().tolist()

            for track_id, class_id in zip(track_ids, class_ids):

                if class_id in vehicle_classes and track_id not in counted_ids:

                    counted_ids.add(track_id)
                    name = vehicle_classes[class_id]
                    counts[name] += 1
                    color = "Unknown"
                    direction = "Unknown"
                    save_vehicle(
                        track_id,
                        name,
                        color,
                        direction
                        )
                    print(f"Saved: ID={track_id}, Type={name}")

        annotated_frame = results[0].plot()

        y = 35

        for name, count in counts.items():

            cv2.putText(
                annotated_frame,
                f"{name}: {count}",
                (20, y),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

            y += 35

        height, width = annotated_frame.shape[:2]
        scale = min(900 / width, 600 / height)

        display_frame = cv2.resize(
            annotated_frame,
            (int(width * scale), int(height * scale))
        )

        cv2.imshow(window_name, display_frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    print("\nFinal Vehicle Count:")
    for name, count in counts.items():
        print(f"{name}: {count}")

    print("Total Vehicles:", len(counted_ids))

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    track_vehicles("rtsp://127.0.0.1:8554/vehicle")
