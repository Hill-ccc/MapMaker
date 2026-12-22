from pathlib import Path
import cv2
import math
import json

def FindProperty(c):
    peri = cv2.arcLength(c,True)
    approx = cv2.approxPolyDP(c , 0.02*peri , True)
    x,y,w,h =  cv2.boundingRect(approx)
    return [x,y,w,h]

def FindCorner(c):
    peri = cv2.arcLength(c,True)
    approx = cv2.approxPolyDP(c , 0.02*peri , True)
    corners = len(approx)
    return corners

def FindCircularity(c):
    peri = cv2.arcLength(c,True)
    area = cv2.contourArea(c)
    return (4*math.pi*area)/(pow(peri,2))

def FindRatio(w , h):
    return w/h

def WhatShape(corners , circularity , ratio):
    with open("database.json", "r") as file:
        data = json.load(file)
    result = ""
    v = 1000000
    for name , type in data.items():
        for name2 , value in type.items():
            c = value["corner"]
            r = value["ratio"]
            cir = value["circularity"]

            distant = pow(pow((c-corners),2) + pow((r-ratio),2) + pow((cir-circularity),2) ,1/2)
            if(distant < v):
                v = distant
                result = name
    return result

if __name__ == "__main__":
    img = cv2.imread("resource/test_pentagon.png")
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    t, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY_INV)
    contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    c = contours[0]

    proper = FindProperty(c)
    corners = FindCorner(c)
    circulartity = FindCircularity(c)
    ratio = FindRatio(proper[2],proper[3])
    print(str(corners) + " " + str(circulartity) + " " + str(ratio))
    shape = WhatShape(corners , circulartity , ratio)
    print(shape)