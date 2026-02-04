import cv2
import time
from rescale import rescaleFrame


def simple_camera_test():
    cv2.destroyAllWindows()

    cap = cv2.VideoCapture(0, cv2.CAP_V4L2)

    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 320)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 240)
    cap.set(cv2.CAP_PROP_FPS, 15)

    while True:
        ret, frame = cap.read()
        if ret:
            rescaled_frame = rescaleFrame(frame)
            gray = cv2.cvtColor(rescaled_frame, cv2.COLOR_BGR2GRAY)
            haarcascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

            faces_rect = haarcascade.detectMultiScale(
                gray, scaleFactor=1.1, minNeighbors=10
            )
            for x, y, w, h in faces_rect:
                cv2.rectangle(gray, (x, y), (x + w, y + h), (50, 120, 0), thickness=2)

            cv2.imshow("Camera Test", gray)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


simple_camera_test()
