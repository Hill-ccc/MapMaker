import cv2

def name_shape(corners,w,h):
    # รับจำนวนมุม คืนชื่อรูปทรง
    if(corners <= 3):
        return "Triangle"
    elif(corners <= 4):
        if(w/h != 1):
            return "Rectangle"
        else:return "Square"
    elif(corners <=8):
        return "Circle"

img = cv2.imread("shapes.png")
gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
_,binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY_INV)
contours ,_ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

for c in contours:
    peri = cv2.arcLength(c,True)
    approx = cv2.approxPolyDP(c , 0.02*peri , True)
    corners = len(approx)
    x,y,w,h =  cv2.boundingRect(approx); 
    name = name_shape(corners,w,h)
    # เขียนชื่อบนรูป
    cv2.putText(img , name ,(int(x) , int(y)), cv2.FONT_HERSHEY_SIMPLEX , 1 ,(0, 0, 255), 2)

cv2.imshow("original", img)
cv2.waitKey(0)
cv2.destroyAllWindows()