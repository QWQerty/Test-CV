import cv2
import numpy as np

def process_image(image_path, canny_threshold1=100, canny_threshold2=200, edge_color=(255, 255, 0), edge_thickness=2):
    image = cv2.imread(image_path)
    if image is None:
        print("Ошибка при загрузке изображения")
        return

    # изображение в оттенки серого
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # фильтр Canny для выделения границ
    edges = cv2.Canny(gray, canny_threshold1, canny_threshold2)

    # маска для границ
    edges_colored = np.zeros_like(image)
    edges_colored[edges != 0] = edge_color 

    # размытие изображения
    blurred_image = cv2.GaussianBlur(image, (15, 15), 0)

    # маска выделяющая границы белым
    mask = np.zeros_like(gray)
    mask[edges != 0] = 255

    # маска без границ
    mask_inv = cv2.bitwise_not(mask)

    # размытие к маске без границ 
    background = cv2.bitwise_and(blurred_image, blurred_image, mask=mask_inv)


    final_result = cv2.add(background, edges_colored)

    cv2.imshow('Original Image', image)
    cv2.imshow('Processed Image', final_result)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


image_path = ''

process_image(image_path)