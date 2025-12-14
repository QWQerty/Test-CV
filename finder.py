import cv2
import numpy as np

image_path = ''
frame = cv2.imread(image_path)

if frame is None:
    print("Ошибка при загрузке изображения")
    exit()

# HSV - H(оттенок), S(насыщенность), V(яркость)
# Определяем диапазон цвета для поиска КРАСНЫЙ
lower_color = np.array([0, 120, 70])  # Нижняя граница (HSV)
upper_color = np.array([10, 255, 255]) # Верхняя граница (HSV)

lower_color2 = np.array([170, 120, 70])  # Нижняя граница (HSV)
upper_color2 = np.array([180, 255, 255]) # Верхняя граница (HSV)

hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

# маска для определения цветов
mask1 = cv2.inRange(hsv, lower_color, upper_color)
mask2 = cv2.inRange(hsv, lower_color2, upper_color2)
mask = mask1 | mask2

# убираем шумы с помощью размытия
mask = cv2.GaussianBlur(mask, (5, 5), 0)

# находим контуры
contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

# контур - шар
if contours:
    for contour in contours:
        (x, y), radius = cv2.minEnclosingCircle(contour)
        center = (int(x), int(y))

        # площадь и периметр
        area = cv2.contourArea(contour)
        perimeter = cv2.arcLength(contour, True)

        # круговидность
        circularity = 4 * np.pi * (area / (perimeter * perimeter)) if perimeter > 0 else 0

        # фильтр по радиусу и круговидности
        if radius > 10 and circularity > 0.8:  # 0.8 - эмпирическое значение для кругов
            cv2.circle(frame, center, int(radius), (255, 255, 0), 4)            # окружность
            cv2.circle(frame, center, 5, (255, 255, 0), 2)                      # центр
            cv2.putText(frame, "Center", (center[0] + 10, center[1] - 10), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)      # подпись

cv2.imshow('Original Image', frame)
cv2.imshow('Mask', mask)
cv2.waitKey(0)
cv2.destroyAllWindows()
