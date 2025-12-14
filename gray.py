import cv2
import numpy as np

drawing = False
start_point = (-1, -1)
end_point = (-1, -1)
img_original = None

def select_rectangle(event, x, y, flags, param):
    global start_point, end_point, drawing, img
    
    if event == cv2.EVENT_LBUTTONDOWN:
        drawing = True
        start_point = (x, y)
        img = img_original.copy()
    
    elif event == cv2.EVENT_MOUSEMOVE:
        if drawing:
            # Обновление конечной точки прямоугольника
            end_point = (x, y)
            img = img_original.copy()  # Сброс к оригиналу 
            
            x1, y1 = start_point
            x2, y2 = end_point
            x1, x2 = min(x1, x2), max(x1, x2)
            y1, y2 = min(y1, y2), max(y1, y2)
            
            # Проверка на валидность координат и наличие области
            if x2 > x1 and y2 > y1 and x2 <= img.shape[1] and y2 <= img.shape[0]:

                selected_area = img[y1:y2, x1:x2]
                gray_area = cv2.cvtColor(selected_area, cv2.COLOR_BGR2GRAY) # в монохром
                
                # Конвертер в исходное изображение 
                gray_area_bgr = cv2.cvtColor(gray_area, cv2.COLOR_GRAY2BGR)
                img[y1:y2, x1:x2] = gray_area_bgr
            
            cv2.imshow("Image", img)
    
    elif event == cv2.EVENT_LBUTTONUP:
        drawing = False
        end_point = (x, y)
        img = img_original.copy()
        
        x1, y1 = start_point
        x2, y2 = end_point
        x1, x2 = min(x1, x2), max(x1, x2)
        y1, y2 = min(y1, y2), max(y1, y2)
        
        # Проверка на валидность координат и наличие области
        if x2 > x1 and y2 > y1 and x2 <= img.shape[1] and y2 <= img.shape[0]:

            selected_area = img[y1:y2, x1:x2]
            gray_area = cv2.cvtColor(selected_area, cv2.COLOR_BGR2GRAY) # в монохром
             
            # Конвертер в исходное изображение
            gray_area_bgr = cv2.cvtColor(gray_area, cv2.COLOR_GRAY2BGR)
            img[y1:y2, x1:x2] = gray_area_bgr
        
        cv2.imshow("Image", img)

img = cv2.imread('')
img_original = img.copy()

cv2.namedWindow("Image")
cv2.setMouseCallback("Image", select_rectangle)

while True:
    cv2.imshow("Image", img)
    key = cv2.waitKey(1) & 0xFF

    if key == ord('q'):
        break

cv2.destroyAllWindows()
