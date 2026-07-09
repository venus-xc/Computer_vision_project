import cv2
import numpy as np

'''img = cv2.imread("lately.jpg")

cv2.imshow("Original", img)

rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

cv2.imshow("RGB", rgb)'''
cap=cv2.VideoCapture(0)

while True:
    ret,frame=cap.read()
    gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    Gaussian_Blurr=cv2.GaussianBlur(gray,(5,5),0)
    edges=cv2.Canny(Gaussian_Blurr,100,200)
    contours, hierarchy = cv2.findContours(edges,cv2.RETR_LIST,cv2.CHAIN_APPROX_SIMPLE)
    largest_area = 0
    largest_contour = None
    for contour in contours:
        area = cv2.contourArea(contour)

        if area > 5000 and area > largest_area:
            
                largest_area = area
                largest_contour = contour

    if largest_contour is not None:
             cv2.drawContours(frame, [largest_contour], -1, (0,255,0), 2)            
    cv2.imshow("Document Scanner", frame)  
   
    '''for contour in contours:
        area = cv2.contourArea(contour)
        print(area)'''
    if cv2.waitKey(1) == 27:
        break


cap.release()
cv2.destroyAllWindows()