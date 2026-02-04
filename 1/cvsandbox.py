import cv2 as cv
import numpy as np
from rescale import rescaleFrame


# img = cv.imread("catimg.jpg")
# personimg = cv.imread("manimg.jpg")
video = cv.VideoCapture(2)
# video = cv.VideoCapture("path_to_video")

"""
if img is not None:
    cv.imshow("cat", img)
    cv.waitKey(0)
"""
if video is not None:
    while True:
        isTrue, frame = video.read()
        # rescaled_frame = rescaleFrame(frame)
        if not isTrue:
            break
        gray = cv.cvtColor(frame, cv.COLOR_BGRGRAY)
        haar_cascade = cv.CascadeClassifier("haarcascade_frontalface_default.xml")

        faces_rect = haar_cascade.detectMultiScale(
            gray, scaleFactor=1.1, minNeighbors=3
        )
        for x, y, w, h in faces_rect:
            cv.rectangle(gray, (x, y), (x + w, y + h), (50, 120, 0), thickness=2)

        cv.imshow("Video", gray)

        if cv.waitKey(20) & 0xFF == ord("d"):
            break

video.release()
cv.destroyAllWindows()


# rescaled_img = rescaleFrame(personimg)
# gray = cv.cvtColor(rescaled_img, cv.COLOR_BGRGRAY)
# thats how you can paint an image green
# rescaled_img[0:100] = 0, 255, 0

# thats how you draw a rectangle
# cv.rectangle(rescaled_img, (0, 0), (250, 50), (0, 255, 0), thickness=2)


# cv.imshow("cat", gray)

# haar_cascade = cv.CascadeClassifier("haarcascade_frontalface_default.xml")

# faces_rect = haar_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=3)

# print(len(faces_rect))

# for x, y, w, h in faces_rect:
#   cv.rectangle(gray, (x, y), (x + w, y + h), (50, 120, 0), thickness=2)
# cv.imshow("Faces", gray)


# cv.waitKey(0)
