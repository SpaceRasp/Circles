import cv2
import numpy as np

eye = cv2.imread("Lesson 4/Blue_Eye.jpg")

#convert to grayscale
gscale = cv2.cvtColor(eye,cv2.COLOR_BGR2GRAY) #algorithm that we will be using for detecting circels can only be don on grayscale immages

#blur the image

blurred = cv2.blur(gscale,(3,3))

#blurring reduces the noise -> unwanted backgorund or unwanted stffs

#Detecting circle - HoughCircles

circles=cv2.HoughCircles(blurred,cv2.HOUGH_GRADIENT,1,20,param1=30,param2=50,minRadius=1,maxRadius=40)

#(x,y,radius)-> returns this value if circle is found and returns None if not found

#Parameters in HoughCircle function
#blurred-> blur image
#cv2.HOUGH_GRADIENT-> modify the image to gradient image
#1 (dp) -> ratio of image resolution It has 2 values : 1 or 2. Where 1 means same resolution that is of the original image
#2 means half of the original image resolution in terms of width and height.

#20-> minDist -> mindistance between the centers of the detected circles.
#Helps in repeated detection of the same circle

#param 1 is gradient value used in edge detection
#param2 is minimum number of votes required to detect as a circle


#check if circles were found

if circles is not None:
    circles = np.uint16(np.around(circles))

#draw circle wherever detected
for i in circles[0, :]:
    x, y, r = i[0], i[1], i[2]
    cv2.circle(eye, (x, y), r, (0, 0, 255), 2)
    cv2.circle(eye, (x, y), 1, (0, 0, 255), 2)
    cv2.imshow("eye", eye)

cv2.waitKey(0)
cv2.destroyAllWindows()