import cv2

import numpy as np
for i in range(x):
    image = cv2.imread(f'./x/{i}.jpg')
    # 转换为灰度图像
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # 对图像进行二值化处理
    ret, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)

    # 查找轮廓
    contours, hierarchy = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

    # 创建一个用于填充的黑色图像
    filled_image = np.zeros_like(image)

    # 定义阈值，指定小面积孔洞的最小尺寸
    threshold_area = 400

    # 遍历轮廓
    for contour in contours:
                # 计算轮廓区域的面积
                area = cv2.contourArea(contour)

                # 如果面积小于阈值，则填充轮廓区域为白色
                if area < threshold_area:
                    cv2.drawContours(thresh, [contour], -1, (255, 255, 255), -1)

    cv2.imwrite(f'./x/{i}/.png',thresh)
