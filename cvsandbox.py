import cv2 as cv
import numpy as np
from rescale import rescaleFrame


img = cv.imread("/mnt/c/Users/Vika/Downloads/catimg.jpg")

# video = cv.VideoCapture("path_to_video")

"""
if img is not None:
    cv.imshow("cat", img)
    cv.waitKey(0)

if video is not None:
    while True:
        isTrue, frame = video.read()
        cv.imshow("Video", frame)

        if cv.waitKey(20) & 0xFF == ord("d"):
            break

    video.release()
    cv.destroyAllWindows()

"""


rescaled_img = rescaleFrame(img)


# thats how you can paint an image green
# rescaled_img[0:100] = 0, 255, 0

# thats how you draw a rectangle
# cv.rectangle(rescaled_img, (0, 0), (250, 50), (0, 255, 0), thickness=2)

cv.putText(rescaled_img, "cat!", (0, 255), cv.FONT_HERSHEY_COMPLEX, 1.0(0, 255, 0), 2)


cv.imshow("cat", rescaled_img)

cv.waitKey(0)
