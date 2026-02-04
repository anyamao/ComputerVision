import cv2 as cv


def rescaleFrame(frame):
    # specify your wanted size
    size = 300000

    difference = float(frame.shape[1] / frame.shape[0])
    width = frame.shape[0]
    height = frame.shape[1]

    # print(width)
    # print(height)
    for i in range(1000000):
        width = int(frame.shape[0] * (i / 100))
        height = int(width / difference)
        if width * height > size * 0.9 and width * height < size * 1.1:
            break

    # print(width)
    # print(height)
    dimensions = (width, height)
    return cv.resize(frame, dimensions, interpolation=cv.INTER_AREA)
