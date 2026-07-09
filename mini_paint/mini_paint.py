import cv2
import numpy as np

# White Canvas
img = np.full((500, 500, 3), 255, dtype=np.uint8)

# Variables
drawing = False
eraser = False

color = (0, 0, 0)   #black pen
brush_size = 5

prev_x = None
prev_y = None


def mouse(event, x, y, flags, param):

    global drawing, prev_x, prev_y

    if event == cv2.EVENT_LBUTTONDOWN:
        drawing = True
        prev_x, prev_y = x, y

    elif event == cv2.EVENT_MOUSEMOVE:

        if drawing:

            if eraser:
                cv2.line(img, (prev_x, prev_y), (x, y),
                         (255, 255, 255), brush_size)

            else:
                cv2.line(img, (prev_x, prev_y), (x, y),
                         color, brush_size)

            prev_x, prev_y = x, y

    elif event == cv2.EVENT_LBUTTONUP:
        drawing = False
        prev_x, prev_y = None, None


cv2.namedWindow("Window")
cv2.setMouseCallback("Window", mouse)

while True:

    cv2.imshow("Window", img)

    key = cv2.waitKey(1)

    if key == ord('r'):
        color = (0, 0, 255)

    elif key == ord('g'):
        color = (0, 255, 0)

    elif key == ord('b'):
        color = (255, 0, 0)

    elif key == ord('k'):
        color = (0, 0, 0)

    elif key == ord('+'):
        brush_size += 1

    elif key == ord('-'):
        if brush_size > 1:
            brush_size -= 1

    elif key == ord('e'):
        eraser = True

    elif key == ord('p'):
        eraser = False
    elif key == ord('c'):
        img[:] = 255    
    
    elif key == 27:
        break
    elif key == ord('s'):
        cv2.imwrite("my_drawing.png", img)
        print("Image Saved!")

cv2.destroyAllWindows()