import cv2
import numpy as np

# 读取图像
for i in range(x):
    image = cv2.imread(f'./xx/{i}.png')

    # 转换为灰度图像
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # 进行图像边缘检测
    edges = cv2.Canny(gray, 100, 200)

    # 寻找图像轮廓
    contours, hierarchy = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    contour_image = np.zeros_like(image)
    # 在图像上绘制轮廓
    cv2.drawContours(contour_image, contours, -1, (255, 255, 255), 1)

    # 显示结果
    cv2.imwrite(f'./xx/{i}.png',contour_image)



