import cv2
import mediapipe as mp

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


            landmarks = []

            for id, lm in enumerate(handLms.landmark):

                cx = int(lm.x * w)
                cy = int(lm.y * h)

                landmarks.append((cx, cy))


            fingers = []


            if landmarks[4][0] > landmarks[3][0]:
                fingers.append(1)
            else:
                fingers.append(0)

   
            tipIds = [8, 12, 16, 20]

            for tip in tipIds:

                if landmarks[tip][1] < landmarks[tip - 2][1]:
                    fingers.append(1)
                else:
                    fingers.append(0)

 
            totalFingers = sum(fingers)


            cv2.putText(
                img,
                f"Fingers : {totalFingers}",
                (20, 70),
                cv2.FONT_HERSHEY_SIMPLEX,
                1.5,
                (0, 255, 0),
                3
            )


            cv2.putText(
                img,
                str(fingers),
                (20, 120),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 0, 255),
                2
            )

    cv2.imshow("Finger Counter", img)

    if cv2.waitKey(1) == 27:   #Esc
        break

cap.release()
cv2.destroyAllWindows()