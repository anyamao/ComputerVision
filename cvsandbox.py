import cv2 as cv

img = cv.imread("large.jpg")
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


def rescaleFrame(frame):
    difference = float(frame.shape[1] / frame.shape[0])
    width = frame.shape[0]
    height = frame.shape[1]

    print(width)
    print(height)
    print()
    for i in range(1000000):
        width = int(frame.shape[0] * (i / 100))
        height = int(width / difference)
        if width * height > 200000 and width * height < 300000:
            break

    print(width)
    print(height)
    dimensions = (width, height)
    return cv.resize(frame, dimensions, interpolation=cv.INTER_AREA)


rescaled_img = rescaleFrame(img)

cv.imshow("cat", rescaled_img)

cv.waitKey(0)
