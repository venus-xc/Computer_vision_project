import cv2
import mediapipe as mp
import pyautogui
import numpy as np
import math
import time

pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0

mpHands = mp.solutions.hands

hands = mpHands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.8,
    min_tracking_confidence=0.8
)

mpDraw = mp.solutions.drawing_utils

screenW, screenH = pyautogui.size()
#print(screenW, screenH)


cap = cv2.VideoCapture(0)

plocX, plocY = 0, 0
clocX, clocY = 0, 0
smoothening = 5

frameR = 0

pTime = 0

lastClick = 0
cooldown = 0.30

while True:

    success, img = cap.read()

    if not success:
        break

    img = cv2.flip(img, 1)

    h, w, c = img.shape
    #print(w, h)

    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    results = hands.process(imgRGB)

    # Draw Active Region
    '''cv2.rectangle(
        img,
        (frameR, frameR),
        (w - frameR, h - frameR),
        (255, 0, 255),
        2
    )'''

    if results.multi_hand_landmarks:

        handLms = results.multi_hand_landmarks[0]

        mpDraw.draw_landmarks(
            img,
            handLms,
            mpHands.HAND_CONNECTIONS
        )

        thumb = handLms.landmark[4]
        index = handLms.landmark[8]
        middle = handLms.landmark[12]

        indexPIP = handLms.landmark[6]
        middlePIP = handLms.landmark[10]

        tx = int(thumb.x * w)
        ty = int(thumb.y * h)

        ix = int(index.x * w)
        iy = int(index.y * h)

        cv2.circle(img, (ix, iy), 10, (255, 0, 255), cv2.FILLED)
        cv2.circle(img, (tx, ty), 10, (255, 0, 255), cv2.FILLED)

   
        indexUp = index.y < indexPIP.y
        middleUp = middle.y < middlePIP.y

        if indexUp and not middleUp:

            mouseX = np.interp(
                ix,
                (frameR, w - frameR),
                (0, screenW)
            )

            mouseY = np.interp(
                iy,
                (frameR, 380),
                (0, screenH)
            )

            # Cursor Smoothing
            clocX = plocX + (mouseX - plocX) / smoothening
            clocY = plocY + (mouseY - plocY) / smoothening
            print(f"ix={ix}, iy={iy}")
            print(f"mouseX={mouseX:.0f}, mouseY={mouseY:.0f}")
            print(f"clocX={clocX:.0f}, clocY={clocY:.0f}")
            pyautogui.moveTo(int(clocX), int(clocY))

            plocX, plocY = clocX, clocY

        elif indexUp and middleUp:

            length = math.hypot(
                ix - tx,
                iy - ty
            )

            cv2.line(
                img,
                (tx, ty),
                (ix, iy),
                (255, 0, 255),
                3
            )

            if length < 35:

                currentTime = time.time()

                if currentTime - lastClick > cooldown:

                    pyautogui.click()

                    lastClick = currentTime

                    cv2.circle(
                        img,
                        (
                            (tx + ix) // 2,
                            (ty + iy) // 2
                        ),
                        12,
                        (0, 255, 0),
                        cv2.FILLED
                    )


    cTime = time.time()

    fps = 1 / (cTime - pTime)

    pTime = cTime

    cv2.putText(
        img,
        f"FPS : {int(fps)}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 0, 0),
        2
    )

    cv2.imshow("AI Virtual Mouse", img)

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()