import cv2
import mediapipe as mp


mpHands = mp.solutions.hands
hands = mpHands.Hands()


mpDraw = mp.solutions.drawing_utils


cap = cv2.VideoCapture(0)

while True:

    success, img = cap.read()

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

            landmarks = []

            for id, lm in enumerate(handLms.landmark):

                cx = int(lm.x * w)
                cy = int(lm.y * h)

                landmarks.append((cx, cy))

            tipY = landmarks[8][1]
            pipY = landmarks[6][1]

            if tipY < pipY:
                cv2.putText(
                    img,
                    "Index Up",
                    (20, 50),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 255, 0),
                    2,
                )
            else:
                cv2.putText(
                    img,
                    "Index Down",
                    (20, 50),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 0, 255),
                    2,
                )

    cv2.imshow("Hand Tracking", img)

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()