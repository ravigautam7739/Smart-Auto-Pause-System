import cv2
import pyautogui
import time

cap = cv2.VideoCapture(0)

face = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

video_paused = False
last_seen = time.time()

while True:

    ret, frame = cap.read()

    frame = cv2.flip(frame, 1)

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face.detectMultiScale(gray, 1.3, 5)

    if len(faces) > 0:

        last_seen = time.time()

        cv2.putText(
            frame,
            "USER DETECTED",
            (40, 60),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0,255,0),
            3
        )

        if video_paused:

            pyautogui.press("space")
            video_paused = False

    else:

        cv2.putText(
            frame,
            "USER LEFT",    
            (40, 60),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0,0,255),
            3
        )

        if time.time() - last_seen > 2 and not video_paused:

            pyautogui.press("space")
            video_paused = True

    cv2.imshow("Smart Pause System", frame)

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()