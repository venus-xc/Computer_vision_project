import cv2
import mediapipe as mp
import math

mpHands = mp.solutions.hands
hands = mpHands.Hands()
mpDraw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

while True:


    success, img = cap.read()

    if not success:
        break


    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    results = hands.process(imgRGB)

    if results.multi_hand_landmarks:

        for handLms in results.multi_hand_landmarks:

            mpDraw.draw_landmarks(
                img,
                handLms,
                mpHands.HAND_CONNECTIONS
            )

            h, w, c = img.shape

            thumb = handLms.landmark[4]

            x1 = int(thumb.x * w)
            y1 = int(thumb.y * h)

            index = handLms.landmark[8]

            x2 = int(index.x * w)
            y2 = int(index.y * h)

            cv2.circle(img, (x1, y1), 10, (255, 255, 255), cv2.FILLED)
            cv2.circle(img, (x2, y2), 10, (255, 255, 255), cv2.FILLED)

            cv2.line(img, (x1, y1), (x2, y2), (255, 0, 0), 3)

            length = math.hypot(x2 - x1, y2 - y1)

            cv2.putText(
                img,
                f"Distance : {int(length)}",
                (20, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 0, 0),
                2
            )

    cv2.imshow("Distance Measurement", img)

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()