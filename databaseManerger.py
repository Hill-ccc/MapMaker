from pathlib import Path
import cv2
import detect_shape
import json

# samples = {
#     "circle_01": {"area": 1250.5, "perimeter": 125.3, "circularity": 0.98},
#     "square_01": {"area": 900.0,  "perimeter": 120.0, "circularity": 0.78},
# }

def FindValue():
    data = {}
    root = Path("Database/Basic Shape")
    for folder in root.iterdir():
        label = folder.name
        value = {}
        for img_path in folder.glob("*.png"):
            img = cv2.imread(str(img_path))
            if(img is not None):
                gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                _, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY_INV)
                contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
                
                c= contours[0]
                corner = detect_shape.FindCorner(c)
                circularity = detect_shape.FindCircularity(c)

                property = detect_shape.FindProperty(c)
                ratio = detect_shape.FindRatio(property[2] , property[3])
                value[img_path.stem] = {"corner": corner , "ratio" : ratio , "circularity" : circularity}
        data[label] = value
    #เขียนลงไฟล์
    with open("database.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

if __name__ == "__main__":
    FindValue()
    # อ่านกลับมา จะได้ dict เหมือนเดิม
    with open("database.json", "r", encoding="utf-8") as f:
        samples = json.load(f)

    print(samples["Circle"]["Circle"]["circularity"])
