import cv2 as cv
import numpy as np

# Start webcam
capture = cv.VideoCapture(0)

# Load Haar cascades
face_cascade = cv.CascadeClassifier(
    cv.data.haarcascades + 'haarcascade_frontalface_default.xml'
)
eye_cascade = cv.CascadeClassifier(
    cv.data.haarcascades + 'haarcascade_eye.xml'
)

while True:
    ret, frame = capture.read()
    if not ret:
        break

    gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.3,
        minNeighbors=5
    )

    for (x, y, w, h) in faces:
        # Draw face rectangle
        cv.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        face_roi_gray = gray[y:y + h, x:x + w]
        face_roi_color = frame[y:y + h, x:x + w]

        eyes = eye_cascade.detectMultiScale(
            face_roi_gray,
            scaleFactor=1.1,
            minNeighbors=4
        )

        eye_centers = []

        for (ex, ey, ew, eh) in eyes[:2]:
            cv.rectangle(
                face_roi_color,
                (ex, ey),
                (ex + ew, ey + eh),
                (0, 0, 255),
                2
            )

            center_x = ex + ew // 2
            center_y = ey + eh // 2
            eye_centers.append((center_x, center_y))

            cv.circle(
                face_roi_color,
                (center_x, center_y),
                3,
                (255, 0, 0),
                -1
            )

        # Calculate head tilt
        if len(eye_centers) == 2:
            (x1, y1), (x2, y2) = eye_centers

            if x2 != x1:  # Avoid divide by zero
                angle = np.degrees(np.arctan((y2 - y1) / (x2 - x1)))

                if angle > 10:
                    text = f"RIGHT TILT : {int(angle)}°"
                elif angle < -10:
                    text = f"LEFT TILT : {int(angle)}°"
                else:
                    text = "STRAIGHT"

                cv.putText(
                    frame,
                    text,
                    (20, 40),
                    cv.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 0, 0),
                    3
                )

    cv.imshow("Face & Eye Detection", frame)

    # Press ESC to exit
    if cv.waitKey(1) & 0xFF == 27:
        break

capture.release()
cv.destroyAllWindows()