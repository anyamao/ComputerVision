import cv2 as cv


def rescaleFrame(frame):
    difference = float(frame.shape[1] / frame.shape[0])
    width = frame.shape[0]
    height = frame.shape[1]

    # print(width)
    # print(height)
    print()
    for i in range(1000000):
        width = int(frame.shape[0] * (i / 100))
        height = int(width / difference)
        if width * height > 200000 and width * height < 300000:
            break

    # print(width)
    # print(height)
    dimensions = (width, height)
    return cv.resize(frame, dimensions, interpolation=cv.INTER_AREA)
