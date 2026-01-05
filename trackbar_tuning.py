import cv2

# Open camera (0 = default webcam)
cap = cv2.VideoCapture(2)

if not cap.isOpened():
    print("Camera not accessible")
    exit()

# Read first frame
ret, frame = cap.read()
if not ret:
    print("Failed to grab frame")
    exit()

# Select ROI (bounding box)
bbox = cv2.selectROI("Select Object", frame, False)
cv2.destroyWindow("Select Object")

# Create CSRT tracker
tracker = cv2.TrackerCSRT_create()
tracker.init(frame, bbox)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    success, bbox = tracker.update(frame)

    if success:
        x, y, w, h = map(int, bbox)
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        cv2.putText(frame, "Tracking", (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
    else:
        cv2.putText(frame, "Lost", (50, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

    cv2.imshow("CSRT Object Tracking", frame)

    if cv2.waitKey(1) & 0xFF == 27:  # ESC to quit
        break

cap.release()
cv2.destroyAllWindows()
