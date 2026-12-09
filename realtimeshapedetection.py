import cv2
import numpy as np
cap = cv2.VideoCapture(0)
cap.set(3, 360)
cap.set(4, 360)
cap.set(10, 360 )

def contour(img):
    contours,hierarchy=cv2.findContours(img,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    for cnt in contours:
        area = cv2.contourArea(cnt)
        print(area)
        if area > 500:  #to avoid noises
                cv2.drawContours(imgcontour,cnt,-1,(255,0,0),1)
                peri=cv2.arcLength(cnt,True)
                print("Perimeter:",peri)
                approx=cv2.approxPolyDP(cnt,0.02*peri,True)
                print(approx)
                objcorner=len(approx)
                x,y,w,h=cv2.boundingRect(cnt)
                cv2.rectangle(imgcontour,(x,y),(x+w,y+h),(255,0,255),2)
                if objcorner == 3 :
                            objtype="Triangle"
                elif objcorner == 4 :
                     k=(w/h)
                     if 0.80<k and k<1.8:
                            objtype="Square"
                     else:
                            objtype="Rectangle"
                elif objcorner>10 :
                            objtype="Round"
                else:
                        objtype="Unidentified"
                cv2.putText(imgcontour,objtype,(int(x+(w/2)),int(y+(h/2))),cv2.FONT_HERSHEY_SIMPLEX,0.25,(0,0,0),1)

while True:
    success, img = cap.read()    #video input
    if not success:
        continue

    imgcontour=img.copy()

    imgGray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

    imgBlur=cv2.GaussianBlur(img,(3,3),0)
    imgCanny=cv2.Canny(img,100,200)
    contour(imgCanny)
    #cv2.imshow("imgBlur",imgBlur)
    #cv2.imshow("img",img)
    #cv2.imshow("imgGray",imgGray)
    #cv2.imshow("imgCanny",imgCanny)
    cv2.imshow("imgContour",imgcontour)
    cv2.waitKey(1)
