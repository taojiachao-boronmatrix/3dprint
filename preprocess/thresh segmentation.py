import cv2
import numpy as np

for i in range(1):
	path = f'data processing/input/0.jpg'
	pointer = cv2.imread(path)
	pointer = cv2.resize(pointer,(512,512))
	grayImage = cv2.cvtColor(pointer, cv2.COLOR_BGR2GRAY)
	_, thresh = cv2.threshold(grayImage, 127, 255, cv2.THRESH_BINARY_INV)
	cv2.imwrite(f'test.jpg', thresh)