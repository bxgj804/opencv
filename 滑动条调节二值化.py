import cv2 as cv
import numpy as np

image = cv.imread('D:/images/1.PNG', 0)


def on_change(x):
    print(x)


cv.namedWindow('control')
cv.createTrackbar('block', 'control', 11, 51, on_change)
cv.createTrackbar('c', 'control', 2, 20, on_change)

while True:
    block = cv.getTrackbarPos('block', 'control')
    if block < 3:
        block = 3
    if block % 2 == 0:
        block += 1
    c = cv.getTrackbarPos('c', 'control')
    result = cv.adaptiveThreshold(image, 255, cv.ADAPTIVE_THRESH_GAUSSIAN_C, cv.THRESH_BINARY, block, c)
    cv.imshow('image', image)
    cv.imshow('result', result)
    if cv.waitKey(1) == 27:
        break
cv.destroyAllWindows()
