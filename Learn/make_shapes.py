import cv2
import numpy as np

img = np.full((300, 600, 3), 255, dtype=np.uint8)
cv2.circle(img, (100, 150), 60, (0, 0, 0), -1)
cv2.rectangle(img, (220, 90), (340, 210), (0, 0, 0), -1)
cv2.rectangle(img, (200,230),(360,260) , (0,0,0), -1)
pts = np.array([[480, 90], [420, 210], [540, 210]])
cv2.fillPoly(img, [pts], (0, 0, 0))
cv2.imwrite("shapes.png", img)

img = cv2.imread("shapes.png")
print(img.shape)
cv2.imshow("original", img)
cv2.waitKey(0)
cv2.destroyAllWindows()

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
t, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY_INV)
cv2.imshow("binary", gray)
cv2.waitKey(0)

contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
print(len(contours))

cv2.drawContours(img, contours, -1, (0, 255, 0), 3)
print(contours[0].shape)  
cv2.imshow("contours", img)
cv2.waitKey(0)

for c in contours:
    peri = cv2.arcLength(c, True)
    approx = cv2.approxPolyDP(c, 0.02 * peri, True)
    print(len(approx))

score = cv2.matchShapes(contours[0], contours[2], cv2.CONTOURS_MATCH_I1, 0)
print(score)