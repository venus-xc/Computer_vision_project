import cv2
import mediapipe as mp
import math
import numpy as np

from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL

from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume


devices = AudioUtilities.GetSpeakers()

interface = devices.Activate(
    IAudioEndpointVolume._iid_,
    CLSCTX_ALL,
    None
)

volume = cast(interface, POINTER(IAudioEndpointVolume))

volRange = volume.GetVolumeRange()

minVol = volRange[0]
maxVol = volRange[1]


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
            index = handLms.landmark[8]

            x1 = int(thumb.x * w)
            y1 = int(thumb.y * h)

            x2 = int(index.x * w)
            y2 = int(index.y * h)

            cv2.circle(img, (x1, y1), 10, (255, 0, 255), cv2.FILLED)
            cv2.circle(img, (x2, y2), 10, (255, 0, 255), cv2.FILLED)

            cv2.line(img, (x1, y1), (x2, y2), (255, 0, 255), 3)

            length = math.hypot(x2 - x1, y2 - y1)


            vol = np.interp(
                length,
                [20, 200],
                [minVol, maxVol]
            )

            volume.SetMasterVolumeLevel(vol, None)

            volPer = np.interp(
                length,
                [20, 200],
                [0, 100]
            )

            cv2.putText(
                img,
                f"Volume : {int(volPer)} %",
                (20, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )

            bar = np.interp(
                length,
                [20, 200],
                [400, 150]
            )

            cv2.rectangle(
                img,
                (50, 150),
                (85, 400),
                (255, 0, 0),
                3
            )

            cv2.rectangle(
                img,
                (50, int(bar)),
                (85, 400),
                (255, 0, 0),
                cv2.FILLED
            )

    cv2.imshow("Volume Controller", img)

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()