import cv2
import numpy as np
# image=cv2.imread("duck.jpg")
# image=cv2.resize(image,(400,500))
#GAUSSIAN BLURRING
# blurred=cv2.GaussianBlur(reimage,(101,101),7) #GB(img_src,ksize,sigmax)
# cv2.imshow("original",reimage)
# cv2.imshow("blurred",blurred)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

#MEDIAN BLURRING
# blurred=cv2.medianBlur(reimage,5)  #medianBlur(source_image,kernelsize()
# cv2.imshow("original",reimage)
# cv2.imshow("blurred",blurred)

#SHARPENING
# sharpening_kernel=np.array([[0,-1,0],[-1,9,-1],[0,-1,0]])
# sharpend=cv2.filter2D(reimage,-1,sharpening_kernel)

#CANNY EDGE DETECTION
# image=cv2.imread("duck.jpg",cv2.IMREAD_GRAYSCALE)
# image=cv2.resize(image,(400,500))
#edges=cv2.Canny(image,50,150)
# ret, thres=cv2.threshold(image,127,255,cv2.THRESH_BINARY)


#BITWISE OPERATION
'''
cv2.bitwiswe_and(img1,img2) :cuts out the non-overlapping shape
cv2.bitwise_or(img1,img2) : everything remains
cv2.bitwise_not(img1)

img1 and img2 height width same
use only black and white
'''
# img1=np.zeros((300,300),dtype=np.uint8)
# img2=np.zeros((300,300),dtype=np.uint8)
#
# cv2.circle(img1,(150,150),100,255,-1)
# cv2.rectangle(img2,(100,100),(250,250),255,-1)
#
#
# bitwise_and=cv2.bitwise_and(img1,img2)
# bitwise_or=cv2.bitwise_or(img1,img2)
# bitwise_not=cv2.bitwise_not(img1)
#
#
# cv2.imshow("circleb",img1)
# cv2.imshow("rectangle",img2)
# cv2.imshow("bitwise_and",bitwise_and)
# cv2.imshow("bitwise_or",bitwise_or)
# cv2.imshow("bitwise_not",bitwise_not)
img=cv2.imread('red triangle.jpg')
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
_, thresh=cv2.threshold(gray,200,255,cv2.THRESH_BINARY)
contours,heirarchy=cv2.findContours(thresh,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
cv2.drawContours(img,contours,-1,(0,255,0),3)




for contour in contours:
    approx=cv2.approxPolyDP(contour,0.01*cv2.arcLength(contour,True),True)

    corners=len(approx)
    if corners==3:
        shape_name="Triangle"

    elif corners==4:
        shape_name="Rectangle"

    elif corners==5:
        shape_name="Pentagon"

    else :
        shape_name="Circle"

    cv2.drawContours(img,[approx],0,(0,255,0),2)
    x=approx.ravel()[0]
    y=approx.ravel()[1]-10
    cv2.putText(img,shape_name,(x,y),cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0),2)









cv2.imshow('contours',img)
cv2.waitKey(0)
cv2.destroyAllWindows()

