import cv2
import numpy as np

for i in range(x):
        imageA = f'.//xx//{i}.jpg'
        imageB = f'.//xx//{i}.jpg'
        imageA = cv2.imread(imageA, 0)
        imageB = cv2.imread(imageB, 0)
        contours, hierarchy = cv2.findContours(imageA, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
        contour = []
        for cont in contours:
                contour.extend(cont)
                min_rect = cv2.minAreaRect(np.array(contour))
                box = cv2.boxPoints(min_rect)
                box = np.int0(box)
                xs = [x[1] for x in box]
                ys = [x[0] for x in box]
                cropimage = imageA[min(xs):max(xs), min(ys):max(ys)]
                imageA = cv2.resize(cropimage, (512, 512))
        # 定义初始的最大交集面积max area
        max_area = cv2.countNonZero(cv2.bitwise_and(imageA, imageB))

        # 定义旋转、平移和缩放变换参数
        angle = 5
        scale = 0.5
        tx, ty = 5, 5

        # 定义最大选代次数
        max_iterations = 100

        # 进入循环
        for i in range(max_iterations):
            # 对规则区域B进行旋转、平移和缩放变换
            M = cv2.getRotationMatrix2D((imageB.shape[1] // 2, imageB.shape[0] // 2), angle, scale)
            M[:, 2] += np.array([tx, ty])
            rotatedB = cv2.warpAffine(imageB, M, (imageB.shape[1], imageB.shape[0]))

            # 计算A和B的交集面积area
            area = cv2.countNonZero(cv2.bitwise_and(imageA, rotatedB))

            # 如果area大于max area，则更新max area和B
            if area > max_area:
                max_area = area
                imageB = rotatedB

            # 如果area不再增加或达到了最大选代次数，则终止循环
            if area <= max_area or i == max_iterations - 1:
                break
        cv2.imwrite(f'.//xx//{i}.jpg', imageA)
